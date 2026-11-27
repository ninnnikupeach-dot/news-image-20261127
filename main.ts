// Copies entry.png from beside this program into MAKEFUN_OUTPUT_DIR (default "/output").
// Part of the news-image-20261127 make.fun entry.
const fs = require("fs");
const path = require("path");

const srcPath: string = path.join(__dirname, "entry.png");
const outDir: string = process.env.MAKEFUN_OUTPUT_DIR || "/output";
fs.mkdirSync(outDir, { recursive: true });
const destPath: string = path.join(outDir, "entry.png");
const data: Buffer = fs.readFileSync(srcPath);
fs.writeFileSync(destPath, data);
process.stdout.write(String(data.length) + "\n");
process.stdout.write(destPath + "\n");
