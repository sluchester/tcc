#include "../03_matter_overlay/ev1527.hpp"
#include <cassert>
#include <cstdio>
#include <vector>
struct P{bool l;unsigned us;};
std::vector<P> word(unsigned code,unsigned t=350){
 std::vector<P> p;
 for(int i=23;i>=0;i--){bool b=(code>>i)&1;p.push_back({true,t*(b?3u:1u)});p.push_back({false,t*(b?1u:3u)});}
 p.push_back({true,t});p.push_back({false,31*t});return p;
}
int feed(Ev1527 &d,const std::vector<P>&p,unsigned &v){int n=0;for(auto x:p)if(d.pulse(x.l,x.us,v))n++;return n;}
int main(){
 const unsigned code=0xABCDEF;unsigned out=0;Ev1527 d(350);
 assert(feed(d,word(code),out)==0); // exige primeiro sincronismo
 assert(feed(d,word(code),out)==1 && out==code);
 auto noisy=word(code);for(size_t i=0;i<noisy.size();i++)noisy[i].us=noisy[i].us*(i%2?110:90)/100;
 assert(feed(d,noisy,out)==1 && out==code);
 auto invalid=word(code);invalid[10].us=700;assert(feed(d,invalid,out)==0);
 assert(feed(d,word(code),out)==1); // sincronismo final recuperou
 auto shortword=word(code);shortword.erase(shortword.begin(),shortword.begin()+2);assert(feed(d,shortword,out)==0);
 auto overlong=word(code);overlong.insert(overlong.begin(),{{true,350},{false,1050}});assert(feed(d,overlong,out)==0);
 d.reset();assert(feed(d,word(0),out)==0);assert(feed(d,word(0),out)==1&&out==0); // filtro de cadastro recusa zero
 PressGate g;
 assert(!g.frame(code,0));assert(g.frame(code,60000));
 for(int i=2;i<30;i++)assert(!g.frame(code,i*60000)); // manter pressionado nao reaciona
 assert(!g.frame(code,2100000));assert(g.frame(code,2160000));
 assert(!g.frame(code+1,2220000));assert(g.frame(code+1,2280000));
 g.reset();assert(!g.frame(code,2400000));
 puts("PASS: decode, jitter sintetico, mensagens invalidas, recuperacao, repeticao e nova pressao.");
}
