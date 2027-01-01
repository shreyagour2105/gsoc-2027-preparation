// Local, offline component checks. Pass a Music Blocks source checkout as the argument.
const { chromium } = require("playwright-core");
const fs = require("node:fs");
const path = require("node:path");
const { pathToFileURL } = require("node:url");
const assert = require("node:assert/strict");

async function main() {
    if (!process.argv[2]) throw new Error("Pass a Music Blocks source directory.");
    const root = path.resolve(process.argv[2]);
    const source = fs.readFileSync(path.join(__dirname, "components.html"), "utf8");
    const fixture = source.replace(/src="(js\/[^"]+)"/g, (_, file) => {
        const absolute = path.join(root, file);
        assert.ok(fs.existsSync(absolute), file);
        return 'src="' + pathToFileURL(absolute).href + '"';
    });
    const dir = fs.mkdtempSync(path.join(require("node:os").tmpdir(), "mb-test-"));
    const file = path.join(dir, "index.html");
    fs.writeFileSync(file, fixture);
    const browser = await chromium.launch({
        executablePath: process.env.CHROMIUM_BIN || undefined,
        headless: true
    });
    try {
        const context = await browser.newContext({ offline: true });
        const page = await context.newPage();
        const errors = [];
        page.on("pageerror", e => errors.push(e.message));
        await page.goto(pathToFileURL(file).href);
        const checks = JSON.parse(await page.locator("#result").innerText({ timeout: 3000 }));
        assert.deepEqual(errors, []);
        assert.equal(checks.length, 8);
        console.log("Chromium", browser.version(), JSON.stringify(checks));
        assert.ok(checks.every(row => row[3]), "Component regression");
    } finally {
        await browser.close();
        fs.rmSync(dir, { recursive: true, force: true });
    }
}
main().catch(e => {
    console.error(e);
    process.exitCode = 1;
});
