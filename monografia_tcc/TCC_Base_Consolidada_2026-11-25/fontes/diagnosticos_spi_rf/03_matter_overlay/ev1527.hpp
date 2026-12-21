#pragma once
#include <cstdint>
// Decoder experimental restrito a 24 bits, H/L nao invertido, razoes 1:3/3:1,
// sincronismo H=1T,L=31T. Nao detecta automaticamente familias de protocolos.
class Ev1527 {
 public:
  explicit Ev1527(uint32_t pulse):t(pulse){}
  void reset(){bits=0;word=0;armed=false;high=0;}
  bool pulse(bool level,uint32_t us,uint32_t &out){
    if(level){high=us;return false;}
    if(!high){reset();return false;}
    uint32_t h=high;high=0;
    if(near(h,t,40)&&near(us,31*t,25)){
      bool valid=armed&&bits==24;
      if(valid)out=word;
      armed=true;word=0;bits=0;return valid;
    }
    if(!armed)return false;
    bool zero=near(h,t,40)&&near(us,3*t,40);
    bool one=near(h,3*t,40)&&near(us,t,40);
    if(bits>=24 || (!zero&&!one)){reset();return false;}
    word=(word<<1)|(one?1:0);++bits;return false;
  }
 private:
  static bool near(uint32_t a,uint32_t b,uint32_t percent){
    return a>=b*(100-percent)/100 && a<=b*(100+percent)/100;
  }
  uint32_t t,high=0,word=0;unsigned bits=0;bool armed=false;
};
// Exige duas mensagens iguais proximas. Suprime repeticoes enquanto o botao
// permanece acionado; nova acao do mesmo codigo exige silencio >=300 ms.
class PressGate {
 public:
  bool frame(uint32_t code,int64_t us){
    bool same=have && code==last && us-last_time<300000;
    if(!same){last=code;have=true;count=1;emitted=false;}
    else if(count<2)++count;
    last_time=us;
    if(count>=2&&!emitted){emitted=true;return true;}
    return false;
  }
  void reset(){have=false;count=0;emitted=false;}
 private:
  bool have=false,emitted=false;unsigned count=0;uint32_t last=0;int64_t last_time=0;
};
