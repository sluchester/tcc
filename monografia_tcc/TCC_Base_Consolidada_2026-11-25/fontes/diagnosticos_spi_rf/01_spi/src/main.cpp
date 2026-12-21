// Diagnostico SPI independente de qualquer biblioteca CC1101.
#include <Arduino.h>
#include <SPI.h>
constexpr int PIN_CS=27, PIN_SCK=18, PIN_MISO=19, PIN_MOSI=23;
bool selectChip() {
  digitalWrite(PIN_CS, LOW);
  uint32_t begin=micros();
  while(digitalRead(PIN_MISO)) {
    if(uint32_t(micros()-begin)>10000) {digitalWrite(PIN_CS,HIGH);return false;}
  }
  return true;
}
bool transferReg(uint8_t address, uint8_t &value, bool read, bool status=false) {
  SPI.beginTransaction(SPISettings(100000,MSBFIRST,SPI_MODE0));
  if(!selectChip()){SPI.endTransaction();return false;}
  SPI.transfer(address | (read ? (status?0xC0:0x80):0));
  uint8_t result=SPI.transfer(read?0:value);
  digitalWrite(PIN_CS,HIGH); SPI.endTransaction();
  if(read)value=result;
  return true;
}
void setup(){
  Serial.begin(115200); delay(500);
  pinMode(PIN_CS,OUTPUT);digitalWrite(PIN_CS,HIGH);
  SPI.begin(PIN_SCK,PIN_MISO,PIN_MOSI,PIN_CS);
  // Inicio da sequencia de reset descrita pela TI.
  digitalWrite(PIN_CS,LOW);delayMicroseconds(10);
  digitalWrite(PIN_CS,HIGH);delayMicroseconds(50);
  SPI.beginTransaction(SPISettings(100000,MSBFIRST,SPI_MODE0));
  bool ok=selectChip();
  if(ok){SPI.transfer(0x30);uint32_t t=micros();while(digitalRead(PIN_MISO)&&micros()-t<10000){};ok=!digitalRead(PIN_MISO);}
  digitalWrite(PIN_CS,HIGH);SPI.endTransaction();
  if(!ok){Serial.println("FAIL: CC1101 nao ficou pronto; confira alimentacao e SPI.");return;}
  uint8_t part=0,version=0,original=0;
  ok=transferReg(0x30,part,true,true)&&transferReg(0x31,version,true,true)&&transferReg(0x09,original,true);
  if(!ok){Serial.println("FAIL: leitura SPI.");return;}
  Serial.printf("PARTNUM=0x%02X VERSION=0x%02X\n",part,version);
  unsigned fails=0;
  for (unsigned i = 0; i < 1000; i++) {
    uint8_t expected = (i & 1) ? 0xA5 : 0x5A;
    uint8_t readback = 0;
    bool writeOk = transferReg(0x09, expected, false);
    bool readOk = transferReg(0x09, readback, true);
    bool good = writeOk && readOk && (readback == expected);
    if (!good) {
      fails++;
    }
    // Mostra somente as primeiras dez tentativas.
    if (i < 10) {
      Serial.printf(
        "TEST %u: escrito=0x%02X lido=0x%02X "
        "writeOk=%u readOk=%u resultado=%s\n",
        i,
        unsigned(expected),
        unsigned(readback),
        unsigned(writeOk),
        unsigned(readOk),
        good ? "OK" : "FALHA"
      );
    }
    delay(1);
  }
  transferReg(0x09,original,false);
  Serial.printf("SPI_TEST,attempts=1000,failures=%u\n",fails);
  Serial.println("PASS requer zero falhas E identidade coerente; nao comprova recepcao RF.");
}
void loop(){delay(1000);}
