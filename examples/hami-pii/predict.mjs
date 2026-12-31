import { readFileSync } from "node:fs";
import { Hami } from "@najdresearch/hami";

const engine = await Hami.load(process.argv[3] === "--font" ? {} : { model: "hami" });
for (const line of readFileSync(process.argv[2], "utf8").trimEnd().split("\n")) {
  const {id, text} = JSON.parse(line);
  const offset = i => Array.from(text.slice(0, i)).length;
  const spans = engine.detect(text).map(({start, end, type}) => ({
    start: offset(start), end: offset(end), type
  }));
  console.log(JSON.stringify({id, spans}));
}
