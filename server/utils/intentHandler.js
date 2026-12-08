import getDHT22Data from "./getDHT22Data.js";

export async function handleIntent(intent) {
  const data = await getDHT22Data();

  if (!data) return "Sorry, I couldn't read the sensor data right now.";

  switch (intent) {
    case "GET_TEMPERATURE":
      return `The room temperature is ${data.temperature}°C.`;

    case "GET_HUMIDITY":
      return `The humidity is ${data.humidity}% in the room.`;

    case "GET_AIR_QUALITY":
      return `The current air quality index is ${data.aqi}.`;

    default:
      // fallback to general AI
      return null;
  }
}
