#!/bin/zsh
# usage: shoot.sh <width> <height> <tag> <path...>
W=$1; H=$2; T=$3; shift 3
playwright-cli resize $W $H >/dev/null
for P in "$@"; do
  N=$(echo $P | sed 's#[/.]#_#g')
  playwright-cli goto "http://127.0.0.1:8765/$P" >/dev/null
  playwright-cli run-code "async page => { await page.evaluate(async () => { for (let y=0; y<document.body.scrollHeight; y+=500){ window.scrollTo(0,y); await new Promise(r=>setTimeout(r,60)); } window.scrollTo(0,0); }); await page.waitForLoadState('networkidle'); await page.waitForTimeout(400); }" >/dev/null
  playwright-cli screenshot --full-page --filename=tools/shots/${T}-${N}.png >/dev/null
  echo tools/shots/${T}-${N}.png
done
