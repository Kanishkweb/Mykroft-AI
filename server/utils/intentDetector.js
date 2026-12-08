export function detectIntent(text) {
  const msg = text.toLowerCase();
  if (msg.includes("temperature")) return "GET_TEMPERATURE";
  if (msg.includes("humidity")) return "GET_HUMIDITY";
  if (msg.includes("air quality") || msg.includes("aqi")) return "GET_AIR_QUALITY";
  return "CHAT";
}
