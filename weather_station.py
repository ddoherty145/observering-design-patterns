class Subject:
    # Both of the following two methods take an
    # observer as an argument; that is, the observer
    # to be registered ore removed.
    def registerObserver(observer):
        pass
    def removeObserver(observer):
        pass
    
    # This method is called to notify all observers
    # when the Subject's state (measuremetns) has changed.
    def notifyObservers():
        pass
    
# The observer class is implemented by all observers,
# so they all have to implemented the update() method. Here
# we're following Mary and Sue's lead and 
# passing the measurements to the observers.
class Observer:
    def update(self, temp, humidity, pressure):
        pass

# WeatherData now implements the subject interface.
class WeatherData(Subject):
    
    def __init__(self):        
        self.observers = []
        self.temperature = 0
        self.humidity = 0
        self.pressure = 0
    
    
    def registerObserver(self, observer):
        # When an observer registers, we just 
        # add it to the end of the list.
        self.observers.append(observer)
        
    def removeObserver(self, observer):
        # When an observer wants to un-register,
        # we just take it off the list.
        self.observers.remove(observer)
    
    def notifyObservers(self):
        # We notify the observers when we get updated measurements 
        # from the Weather Station.
        for ob in self.observers:
            ob.update(self.temperature, self.humidity, self.pressure)
    
    def measurementsChanged(self):
        self.notifyObservers()
    
    def setMeasurements(self, temperature, humidity, pressure):
        self.temperature = temperature
        self.humidity = humidity
        self.pressure = pressure
        
        self.measurementsChanged()
    
    # other WeatherData methods here.

class CurrentConditionsDisplay(Observer):
    
    def __init__(self, weatherData):        
        self.temerature = 0
        self.humidity = 0
        self.pressure = 0
        
        self.weatherData = weatherData # save the ref in an attribute.
        weatherData.registerObserver(self) # register the observer 
                                           # so it gets data updates.
    def update(self, temperature, humidity, pressure):
        self.temerature = temperature
        self.humidity = humidity
        self.pressure = pressure
        self.display()
        
    def display(self):
        print("Current conditions:", self.temerature, 
              "F degrees and", self.humidity,"[%] humidity",
              "and pressure", self.pressure)
        
class StatisticsDisplay(Observer):
    
    def __init__(self, weatherData):
        self.temperatures = []
        self.humidities = []
        self.pressures = []
        
        self.weatherData = weatherData
        weatherData.registerObserver(self)
    
    def update(self, temperature, humidity, pressure):
        self.temperatures.append(temperature)
        self.humidities.append(humidity)
        self.pressures.append(pressure)
        self.display()
    
    def display(self):
        if not self.temperatures:
            return
        
        temp_min = min(self.temperatures)
        temp_avg = sum(self.temperatures) / len(self.temperatures)
        temp_max = max(self.temperatures)
        
        humidity_min = min(self.humidities)
        humidity_avg = sum(self.humidities) / len(self.humidities)
        humidity_max = max(self.humidities)
        
        pressure_min = min(self.pressures)
        pressure_avg = sum(self.pressures) / len(self.pressures)
        pressure_max = max(self.pressures)
        
        print("Statistics: Temperature - Min:", temp_min, "Avg:", round(temp_avg, 1), 
              "Max:", temp_max, "| Humidity - Min:", humidity_min, "Avg:", round(humidity_avg, 1),
              "Max:", humidity_max, "| Pressure - Min:", pressure_min, "Avg:", round(pressure_avg, 1),
              "Max:", pressure_max)

class ForecastDisplay(Observer):
    
    def __init__(self, weatherData):
        self.temperature = 0
        self.humidity = 0
        self.pressure = 0
        
        self.weatherData = weatherData
        weatherData.registerObserver(self)
    
    def update(self, temperature, humidity, pressure):
        self.temperature = temperature
        self.humidity = humidity
        self.pressure = pressure
        self.display()
    
    def display(self):
        forecast_temp = self.temperature + 0.11 * self.humidity + 0.2 * self.pressure
        forecast_humidity = self.humidity - 0.9 * self.humidity
        forecast_pressure = self.pressure + 0.1 * self.temperature - 0.21 * self.pressure
        
        print("Forecast:", round(forecast_temp, 1), "F degrees and", 
              round(forecast_humidity, 1), "[%] humidity and pressure", 
              round(forecast_pressure, 1))
    
    
class WeatherStation:
    def main(self):
        weather_data = WeatherData()
        current_display = CurrentConditionsDisplay(weather_data)
        statistics_display = StatisticsDisplay(weather_data)
        forecast_display = ForecastDisplay(weather_data)
        
        weather_data.setMeasurements(80, 65,30.4)
        weather_data.setMeasurements(82, 70,29.2)
        weather_data.setMeasurements(78, 90,29.2)
        
        # un-register the observer
        weather_data.removeObserver(current_display)
        weather_data.setMeasurements(120, 100,1000)
    
        

if __name__ == "__main__":
    w = WeatherStation()
    w.main()