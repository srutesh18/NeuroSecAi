/*
  NeuroSec AI - EEG Signal Acquisition System
  Arduino UNO with AD8232 ECG/EEG Sensor Module
  
  Hardware Setup:
  - AD8232 Signal Output -> A0
  - AD8232 Lead-Off Detection (LOD+) -> Pin 10
  - AD8232 Lead-Off Detection (LOD-) -> Pin 11
  - Status LED -> Pin 13
  
  Data Format: 8 fields (CSV)
  Timestamp_ms, Raw_Signal, Voltage_V, Signal_Quality, LeadOff_Status, 
  Min_Amplitude, Avg_Amplitude, Max_Amplitude
*/

// Pin definitions
const int SIGNAL_PIN = A0;      // Analog input for EEG signal
const int LOD_PLUS = 10;        // Lead-off detection positive
const int LOD_MINUS = 11;       // Lead-off detection negative
const int STATUS_LED = 13;      // Status indicator

// Signal processing parameters
const int FILTER_SIZE = 5;      // Moving average window size
const int BASELINE_SAMPLES = 100;
const float VOLTAGE_REF = 3.3;  // Reference voltage for 3.3V system
const int ADC_RESOLUTION = 1023;

// Global variables
unsigned long startTime = 0;
int filterBuffer[FILTER_SIZE];
int filterIndex = 0;
int baselineValue = 0;
boolean leadOffDetected = false;

// Statistics tracking
int minValue = 1023;
int maxValue = 0;
long sumValue = 0;
int sampleCount = 0;

void setup() {
  // Initialize serial communication
  Serial.begin(9600);
  
  // Configure pins
  pinMode(SIGNAL_PIN, INPUT);
  pinMode(LOD_PLUS, INPUT);
  pinMode(LOD_MINUS, INPUT);
  pinMode(STATUS_LED, OUTPUT);
  
  // Initialize filter buffer
  for (int i = 0; i < FILTER_SIZE; i++) {
    filterBuffer[i] = 0;
  }
  
  // Calibrate baseline
  Serial.println("Calibrating baseline...");
  int baselineSum = 0;
  for (int i = 0; i < BASELINE_SAMPLES; i++) {
    baselineSum += analogRead(SIGNAL_PIN);
    delay(10);
  }
  baselineValue = baselineSum / BASELINE_SAMPLES;
  Serial.print("Baseline: ");
  Serial.println(baselineValue);
  Serial.println("Starting signal acquisition...");
  
  startTime = millis();
  minValue = 1023;
  maxValue = 0;
  sumValue = 0;
  sampleCount = 0;
  
  digitalWrite(STATUS_LED, HIGH);  // LED on = ready
}

void loop() {
  // Read lead-off detection
  leadOffDetected = (digitalRead(LOD_PLUS) == HIGH) || (digitalRead(LOD_MINUS) == HIGH);
  
  // Read analog signal
  int rawSignal = analogRead(SIGNAL_PIN);
  
  // Apply moving average filter
  filterBuffer[filterIndex] = rawSignal;
  filterIndex = (filterIndex + 1) % FILTER_SIZE;
  
  int filteredSignal = 0;
  for (int i = 0; i < FILTER_SIZE; i++) {
    filteredSignal += filterBuffer[i];
  }
  filteredSignal /= FILTER_SIZE;
  
  // Validate signal is in reasonable range
  if (filteredSignal < 50 || filteredSignal > 970) {
    // Invalid signal, skip this sample
    delay(10);
    return;
  }
  
  // Convert to voltage
  float voltage = (filteredSignal * VOLTAGE_REF) / ADC_RESOLUTION;
  
  // Calculate signal quality (0=poor, 1=good)
  int signalQuality = leadOffDetected ? 0 : 1;
  
  // Update statistics
  if (filteredSignal < minValue) minValue = filteredSignal;
  if (filteredSignal > maxValue) maxValue = filteredSignal;
  sumValue += filteredSignal;
  sampleCount++;
  
  int avgValue = (sampleCount > 0) ? (sumValue / sampleCount) : baselineValue;
  
  // Update LED status
  if (leadOffDetected) {
    // Blink LED if poor signal
    digitalWrite(STATUS_LED, (millis() / 500) % 2);
  } else {
    // Solid LED if good signal
    digitalWrite(STATUS_LED, HIGH);
  }
  
  // Output data in CSV format: timestamp, signal, voltage, quality, lead_off, min, avg, max
  unsigned long timestamp = millis();
  Serial.print(timestamp);
  Serial.print(",");
  Serial.print(filteredSignal);
  Serial.print(",");
  Serial.print(voltage, 3);  // 3 decimal places
  Serial.print(",");
  Serial.print(signalQuality);
  Serial.print(",");
  Serial.print(leadOffDetected ? 1 : 0);
  Serial.print(",");
  Serial.print(minValue);
  Serial.print(",");
  Serial.print(avgValue);
  Serial.print(",");
  Serial.println(maxValue);
  
  // Sample rate: ~100 Hz (10ms per sample)
  delay(10);
}
