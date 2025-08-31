#include <Servo.h> 

Servo Mouth;   // Servo object for Mouth

String inputString = "";  // buffer to store incoming serial data

void setup() {
  Serial.begin(9600);   // start serial communication at 9600 baud
  Mouth.attach(9); //Attach mouth servo 
}

void loop() {
  if (Serial.available() > 0) {
    // read a line of serial data until newline '\n'
    inputString = Serial.readStringUntil('\n');  
    if (inputString =="Open"){
      Mouth.write(0); 
    }
    else if (inputString=="Close"){
      Mouth.write(180);
    }

 
  }
}
