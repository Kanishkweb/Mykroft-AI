import dotenv from "dotenv";
dotenv.config();
import express from "express";
import fs from "fs";
import Groq from "groq-sdk";
const router = express.Router();
console.log(process.env.GROQ_API_KEY);
const groq = new Groq();
async function main() {
  const transcription = await groq.audio.transcriptions.create({
    file: fs.createReadStream("input.wav"),
    model: "whisper-large-v3-turbo",
    temperature: 0,
    response_format: "verbose_json",
  });
  console.log(transcription.text);
}

main();
export default router;
