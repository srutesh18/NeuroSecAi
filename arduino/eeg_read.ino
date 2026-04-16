/*
 * NeuroSec AI - EEG Signal Reader
 * AD8232 Bio-Signal Sensor connected to Arduino Uno
 * 
 * Circuit Connection:
 * AD8232 Signal (Output) -> Arduino Pin A0
 * AD8232 GND -> Arduino GND
 * AD8232 VCC -> Arduino 5V
 * 
 * Optional: AD8232 LOD+ and LOD- pins indicate signal quality
 */

// Define the analog pin where AD8232 output is connected
const int sensorPin = A0;  // Analog input pin A0

// Sampling configuration
const int baudRate = 9600;     // Serial communication speed
const int delayMs = 10;        // Delay between readings (10ms = ~100Hz sampling)

void setup() {
  // Initialize serial communication
  Serial.begin(baudRate);
  
  // Initialize the sensor pin as input
  pinMode(sensorPin, INPUT);
  
  // Print header when connection starts
  Serial.println("=== NeuroSec AI - EEG Signal Reader ===");
  Serial.println("Sampling Rate: ~100 Hz");
  Serial.println("Starting signal acquisition...");
  Serial.println("---");
}

void loop() {
  // Read the analog value from the sensor (0-1023)
  int sensorValue = analogRead(sensorPin);
  
  // Convert analog reading to voltage (0-5V)
  float voltage = sensorValue * (5.0 / 1023.0);
  
  // Send data via Serial
  // Format: timestamp(ms), raw_value, voltage(V)
  Serial.print(millis());
  Serial.print(",");
  Serial.print(sensorValue);
  Serial.print(",");
  Serial.println(voltage);
  
  // Wait before next reading (adjust for different sampling rates)
  delay(delayMs);
}
