/*
 * NeuroSec AI - Advanced Bio-Signal Reader
 * AD8232 Sensor with Lead-Off Detection and Signal Filtering
 *
 * Circuit Connection:
 * AD8232 OUTPUT -> Arduino A0
 * AD8232 LO-    -> Arduino 10
 * AD8232 LO+    -> Arduino 11
 * AD8232 GND    -> Arduino GND
 * AD8232 3.3V   -> Arduino 3.3V
 * Optional LED  -> Arduino 13
 */

const int sensorPin = A0;
const int lodMinus = 10;
const int lodPlus = 11;
const int statusLED = 13;

const int baudRate = 9600;
const int samplingRate = 10;
const int filterSize = 5;
const int calibrationReadings = 100;

int sensorReadings[filterSize] = {0};
int filterIndex = 0;
int baselineValue = 512;
int minValue = 1023;
int maxValue = 0;
float avgValue = 512.0;

bool signalQualityGood = true;
unsigned long lastUpdate = 0;
unsigned long statsUpdateInterval = 1000;

void setup() {
  Serial.begin(baudRate);

  pinMode(lodMinus, INPUT);
  pinMode(lodPlus, INPUT);
  pinMode(statusLED, OUTPUT);

  Serial.println("=== NeuroSec AI - Advanced Bio-Signal Reader ===");
  Serial.println("Starting calibration...");
  calibrateBaseline();
  Serial.println("Calibration complete!");
  Serial.println("Format: Time,Signal,Voltage,Quality,LeadOff,Min,Avg,Max");
  Serial.println("---");
}

void loop() {
  bool leadOffDetected = checkLeadOff();

  int rawValue = analogRead(sensorPin);
  int filteredValue = applyMovingAverage(rawValue);

  signalQualityGood = !leadOffDetected && (filteredValue > 50 && filteredValue < 970);

  updateStatusLED(signalQualityGood);
  updateStatistics(filteredValue);

  float voltage = filteredValue * (3.3 / 1023.0);

  sendData(filteredValue, voltage, signalQualityGood, leadOffDetected);

  delay(samplingRate);
}

bool checkLeadOff() {
  return (digitalRead(lodMinus) == HIGH || digitalRead(lodPlus) == HIGH);
}

int applyMovingAverage(int value) {
  sensorReadings[filterIndex] = value;
  filterIndex = (filterIndex + 1) % filterSize;

  int sum = 0;
  for (int i = 0; i < filterSize; i++) {
    sum += sensorReadings[i];
  }
  return sum / filterSize;
}

void updateStatistics(int value) {
  if (value < minValue) minValue = value;
  if (value > maxValue) maxValue = value;

  avgValue = (avgValue * 0.9) + (value * 0.1);

  if (millis() - lastUpdate > statsUpdateInterval) {
    lastUpdate = millis();
  }
}

void updateStatusLED(bool quality) {
  if (quality) {
    digitalWrite(statusLED, HIGH);
  } else {
    if ((millis() / 200) % 2 == 0) {
      digitalWrite(statusLED, HIGH);
    } else {
      digitalWrite(statusLED, LOW);
    }
  }
}

void calibrateBaseline() {
  Serial.println("Calibrating... Keep electrodes still...");

  long sum = 0;
  for (int i = 0; i < calibrationReadings; i++) {
    sum += analogRead(sensorPin);
    delay(10);
  }

  baselineValue = sum / calibrationReadings;
  Serial.print("Baseline: ");
  Serial.println(baselineValue);
}

void sendData(int signal, float voltage, bool quality, bool leadOff) {
  Serial.print(millis());
  Serial.print(",");
  Serial.print(signal);
  Serial.print(",");
  Serial.print(voltage, 2);
  Serial.print(",");
  Serial.print(quality ? "1" : "0");
  Serial.print(",");
  Serial.print(leadOff ? "1" : "0");
  Serial.print(",");
  Serial.print(minValue);
  Serial.print(",");
  Serial.print((int)avgValue);
  Serial.print(",");
  Serial.println(maxValue);
}
