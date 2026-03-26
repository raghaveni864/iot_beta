void setup() {
  Serial.begin(9600);
  pinMode(7, OUTPUT);  // Example: LED / Relay / Motor
}

void loop() {
  if (Serial.available()) {
    char cmd = Serial.read();

    if (cmd == '1') {
      digitalWrite(7, HIGH);  // Face matched → ON
    }
    else if (cmd == '0') {
      digitalWrite(7, LOW);   // OFF
    }
  }
}