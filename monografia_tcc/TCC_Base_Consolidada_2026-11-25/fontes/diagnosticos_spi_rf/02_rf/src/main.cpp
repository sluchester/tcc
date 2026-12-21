// Bancada Arduino: PIN_RX, cadastro temporario A/B, replay RF e exportacao de perfil.
// Fixado para SmartRC v2.5.7 e rc-switch 2.6.4. Nao misturar com a API v3.
#include <Arduino.h>
#include <ELECHOUSE_CC1101_SRC_DRV.h>
#include <RCSwitch.h>
constexpr int PIN_CS=27,PIN_SCK=18,PIN_MISO=19,PIN_MOSI=23,PIN_TX=26,PIN_RX=25;
constexpr float MHZ=433.92f; // HIPOTESE para o controle novo. Confirmar no produto/medicao.
RCSwitch rf;
struct Code {unsigned long value=0;unsigned bits=0,protocol=0,pulse=0;} slots[2],last;
String input;
uint32_t count=0;
void receiveMode(){
  // CC1101 GDO0 em alta impedancia em PIN_RX; GDO2 fornece os pulsos.
  rf.disableTransmit();pinMode(PIN_TX,INPUT);
  ELECHOUSE_cc1101.SpiWriteReg(0x02,0x2E);
  ELECHOUSE_cc1101.SetRx();
  rf.enableReceive(digitalPinToInterrupt(PIN_RX));
}
void replay(unsigned n){
  Code c=slots[n];if(!c.value){Serial.println("ERR,cadastre com a/b antes");return;}
  rf.disableReceive();
  // Em modo assincrono, o CC1101 usa GDO0 como entrada de PIN_TX.
  pinMode(PIN_TX,OUTPUT);digitalWrite(PIN_TX,LOW);
  ELECHOUSE_cc1101.SetTx(); delay(2);
  rf.enableTransmit(PIN_TX);rf.setProtocol(c.protocol);rf.setPulseLength(c.pulse);rf.setRepeatTransmit(8);
  Serial.printf("TX_BEGIN,%lu,%lu,%u,%u,%u\n",millis(),c.value,c.bits,c.protocol,c.pulse);
  rf.send(c.value,c.bits);
  digitalWrite(PIN_TX,LOW);ELECHOUSE_cc1101.SpiStrobe(0x36);
  receiveMode();rf.resetAvailable();
  Serial.printf("TX_END,%lu\n",millis());
}
void dump(){
  rf.disableReceive();ELECHOUSE_cc1101.SpiStrobe(0x36);
  Serial.print("REGS");
  for(unsigned a=0;a<=0x2E;a++)Serial.printf(",%02X",ELECHOUSE_cc1101.SpiReadReg(a));
  Serial.println();receiveMode();
}
void command(const String &s){
  if(s=="a"||s=="b"){
    if(!last.value){Serial.println("ERR,pressione o controle primeiro");return;}
    unsigned n=s=="a"?0:1;slots[n]=last;
    Serial.printf("SAVED,%c,%lu,%u,%u,%u\n",n?'B':'A',last.value,last.bits,last.protocol,last.pulse);
  }else if(s=="txa")replay(0);
  else if(s=="txb")replay(1);
  else if(s=="dump")dump();
  else Serial.println("Comandos: a / b (salva ultimo RX em RAM), txa / txb, dump.");
}
void setup(){
  Serial.begin(115200);delay(500);
  ELECHOUSE_cc1101.setSpiPin(PIN_SCK,PIN_MISO,PIN_MOSI,PIN_CS);
  // A v2.5.7 tem esperas sem timeout: execute 01_spi antes.
  ELECHOUSE_cc1101.Init();
  if(!ELECHOUSE_cc1101.getCC1101()){Serial.println("FAIL,CC1101");while(true)delay(1000);}
  ELECHOUSE_cc1101.setCCMode(false);
  ELECHOUSE_cc1101.setModulation(2);
  ELECHOUSE_cc1101.setMHZ(MHZ);
  ELECHOUSE_cc1101.SpiWriteReg(0x0C,0x00); // sem offset empirico da biblioteca antiga
  ELECHOUSE_cc1101.setRxBW(203.125); // kHz, ponto inicial a ensaiar
  ELECHOUSE_cc1101.setDRate(4.8);    // kbaud do modem, nao a frequencia RF
  ELECHOUSE_cc1101.setSyncMode(0);
  ELECHOUSE_cc1101.setManchester(false);
  ELECHOUSE_cc1101.setDcFilterOff(true);
  ELECHOUSE_cc1101.setPA(-10); // ensaio de curta distancia, com antena
  ELECHOUSE_cc1101.SpiWriteReg(0x08,0x30); // serial assincrono, sem CRC/whitening
  ELECHOUSE_cc1101.SpiWriteReg(0x07,0x00);
  ELECHOUSE_cc1101.SpiWriteReg(0x00,0x0D); // GDO2 = dados assincronos
  // Ponto inicial baseado no intervalo sugerido pela DN022; validar na bancada.
  ELECHOUSE_cc1101.SpiWriteReg(0x1B,0x04);
  ELECHOUSE_cc1101.SpiWriteReg(0x1C,0x00);
  ELECHOUSE_cc1101.SpiWriteReg(0x1D,0x92);
  rf.setReceiveTolerance(40);
  receiveMode();
  Serial.println("READY,RX; codigo,comprimento,protocolo,pulso serao observados, nao presumidos.");
}
void loop(){
  if(rf.available()){
    last.value=rf.getReceivedValue();
    last.bits=rf.getReceivedBitlength();
    last.protocol=rf.getReceivedProtocol();
    last.pulse=rf.getReceivedDelay();
    rf.resetAvailable();
    Serial.printf("RX,%lu,%lu,%lu,%u,%u,%u\n",millis(),static_cast<unsigned long>(++count),last.value,last.bits,last.protocol,last.pulse);
  }
  while(Serial.available()){
    char c=Serial.read();
    if(c=='\n'){input.trim();command(input);input="";}
    else if(c!='\r' && input.length()<80)input+=c;
  }
  delay(1);
}
