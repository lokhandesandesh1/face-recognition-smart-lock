#include <Servo.h>
Servo myServo;
#define BUZZER 7
int servoPin = 9;
bool isUnlocked = false;
unsigned long unlockTime = 0;
void setup() {
Serial.begin(9600);
myServo.attach(servoPin);
pinMode(BUZZER, OUTPUT);
myServo.write(0); // Initial locked
}
void loop() {
if (Serial.available()) {
String command = Serial.readStringUntil('\n');
command.trim();
if (command == "UNLOCK") {
digitalWrite(BUZZER, HIGH); // One short beep
delay(150);
digitalWrite(BUZZER, LOW);
 
myServo.write(120); // Open
isUnlocked = true;
unlockTime = millis();
}
else if (command == "LOCK") {
myServo.write(0); // Close immediately
isUnlocked = false;
// Continuous distinct buzz for unauthorized
for (int i = 0; i < 3; i++) {
digitalWrite(BUZZER, HIGH);
delay(200);
digitalWrite(BUZZER, LOW);
delay(100);
}
}
}
// Relock after 5 sec if unlocked
if (isUnlocked && millis() - unlockTime > 5000) {
myServo.write(0);
isUnlocked = false;
}
}