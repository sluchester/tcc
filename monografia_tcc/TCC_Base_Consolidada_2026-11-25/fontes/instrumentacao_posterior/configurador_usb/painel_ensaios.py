import time
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from metricas import export, payload


class Panel:
    def __init__(self, app):
        self.app = app
        self.busy = False
        self.phase = 'desconhecido'
        self.target = None
        self.dump = []
        self.collecting = False
        self.deadline = None
        self.last_poll = 0
        self.was_connected = False
        self.window = tk.Toplevel(app.root)
        self.window.title('Ensaios de desempenho — RF → Matter')
        self.window.geometry('720x390')
        self.window.protocol('WM_DELETE_WINDOW', self.window.withdraw)
        body = ttk.Frame(self.window, padding=18)
        body.pack(fill='both',expand=True)
        ttk.Label(body,text='Ensaio com pressões contabilizadas',font=('Sans',15,'bold')).pack(anchor='w')
        ttk.Label(body,text='Use 1 s de pressão e 2 s de pausa. Alterne A/B.\n'
                  'Não use comandos manuais ou outro controle durante o ensaio.').pack(anchor='w',pady=10)
        row = ttk.Frame(body); row.pack(fill='x')
        ttk.Label(row,text='Pressões planejadas (1–200):').pack(side='left')
        self.planned = tk.StringVar(value='100')
        ttk.Entry(row,textvariable=self.planned,width=8).pack(side='left',padx=8)
        self.start = ttk.Button(row,text='Iniciar ensaio',command=self.begin); self.start.pack(side='right')
        row = ttk.Frame(body); row.pack(fill='x',pady=12)
        ttk.Label(row,text='Pressões realmente realizadas:').pack(side='left')
        self.actual = tk.StringVar(value='100')
        ttk.Entry(row,textvariable=self.actual,width=8).pack(side='left',padx=8)
        self.stop = ttk.Button(row,text='Encerrar coleta',command=self.finish); self.stop.pack(side='right')
        row = ttk.Frame(body); row.pack(fill='x')
        self.query = ttk.Button(row,text='Consultar ensaio',command=lambda:self.send('status')); self.query.pack(side='left')
        self.save = ttk.Button(row,text='Exportar CSV + resumo',command=self.save_dump); self.save.pack(side='right')
        self.message = tk.StringVar(value='Conecte ao gateway e consulte o ensaio.')
        ttk.Label(body,textvariable=self.message,wraplength=675).pack(anchor='w',pady=15)
        ttk.Label(body,text='Os tempos terminam na resposta Matter; não medem o instante físico do LED.',
                  wraplength=675).pack(anchor='w')
        self.window.withdraw()
        self.app.root.after(200,self.tick)

    def show(self):
        self.window.deiconify(); self.window.lift()
        if self.app.connected:self.send('status')

    def send(self, command):
        if self.app.connected and self.app.link:
            self.app.link.send('matter esp perf ' + command)

    def begin(self):
        try:
            n=int(self.planned.get())
            if not 1<=n<=200:raise ValueError
        except ValueError:
            messagebox.showerror('Ensaio','Informe de 1 a 200 pressões planejadas.');return
        if not messagebox.askyesno('Iniciar ensaio','O novo ensaio substitui os registros anteriores na RAM do gateway.\n'
                                   'Exporte o ensaio anterior antes de continuar. Iniciar?'):return
        self.busy=True
        self.message.set('Solicitando início; aguarde phase=running antes de pressionar o controle.')
        self.send('start ' + str(n)); self.send('status')

    def finish(self):
        try:
            n=int(self.actual.get())
            if not 1<=n<=10000:raise ValueError
        except ValueError:
            messagebox.showerror('Ensaio','Informe quantas pressões foram realmente realizadas.');return
        self.send('stop ' + str(n)); self.send('status')
        self.message.set('Encerrando coleta; aguardando resultados pendentes (até aproximadamente 8 s).')

    def save_dump(self):
        path=filedialog.asksaveasfilename(defaultextension='.csv',initialfile='ensaio_1m_visada.csv',
                                         filetypes=[('CSV','*.csv')])
        if not path:return
        self.target=path; self.collecting=False; self.dump=[]
        self.deadline=time.monotonic()+15
        self.send('dump')
        self.message.set('Recebendo e verificando registros do gateway…')

    def receive(self,line):
        p=payload(line)
        if p is None:return
        if p.startswith('METRIC_STATE,'):
            try:
                parts=dict(item.split('=',1) for item in p.split(',')[1:])
                if parts.get('phase') not in ('idle','running','draining','finished'):
                    return
                int(parts['session']);int(parts['trial'])
            except (ValueError,KeyError):
                return  # Não permitir que linha serial misturada derrube a GUI.
            self.phase=parts.get('phase','desconhecido')
            self.busy=self.phase in ('running','draining')
            if self.target is None:
                self.message.set('Gateway: ' + ', '.join(f'{k}={v}' for k,v in parts.items()))
        if not self.target:return
        if p.startswith('METRIC_BEGIN,'):
            self.dump=[]; self.collecting=True
        if self.collecting:self.dump.append(line)
        if p.startswith('METRIC_END,') and self.collecting:
            self.collecting=False; self.deadline=None
            try:
                result=export('\n'.join(self.dump)+'\n',self.target)
                latency=result['rf_to_confirmation']
                self.message.set(f"Exportado: {self.target}\nReconhecidos: {result['recognized']}; "
                    f"sucessos Matter: {result['results']['success']}; "
                    f"mediana: {latency['median_ms']} ms; p95: {latency['p95_ms']} ms.")
            except (ValueError,OSError,KeyError) as exc:
                messagebox.showerror('Exportação não concluída',str(exc))
                self.message.set('Dump inválido ou falha ao salvar. Consulte e exporte novamente.')
            finally:
                self.target=None

    def tick(self):
        now=time.monotonic()
        if not self.app.connected:
            self.busy=False; self.phase='desconhecido'
            if self.target:
                self.target=None; self.collecting=False
                self.message.set('USB desconectada durante exportação. Reconecte e consulte o ensaio.')
        elif not self.was_connected:
            self.send('status')
        self.was_connected = self.app.connected
        if self.app.connected and self.busy and now-self.last_poll>2:
            self.last_poll=now; self.send('status')
        if self.target and self.deadline and now>self.deadline:
            self.target=None; self.collecting=False
            self.message.set('Sem dump completo. Confira phase=finished e tente exportar novamente.')
        connected=self.app.connected and self.app.session.pending is None
        self.start.configure(state='normal' if connected and not self.busy and not self.target else 'disabled')
        self.stop.configure(state='normal' if connected and self.phase=='running' else 'disabled')
        self.save.configure(state='normal' if connected and self.phase=='finished' and not self.target else 'disabled')
        self.query.configure(state='normal' if connected else 'disabled')
        self.app.root.after(200,self.tick)
