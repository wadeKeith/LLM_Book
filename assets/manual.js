// Same two number tokens and shared key/value lookup as examples/manual.py.
const control = id => document.getElementById(id);

function updateManual() {
  const numbers = control("tokens").value.split(",");
  const mass = Number(control("mass").value);
  const degrees = Number(control("angle").value);
  const radians = degrees * Math.PI / 180;
  const prefix = ["BOS", "P", "R2", ...numbers, "limit"];
  const values = { R2: 2, 20: -2, 30: 2 };
  let numerator = 0;
  let denominator = 0;

  prefix.forEach((token, index) => {
    const distance = prefix.length - 1 - index;
    const base = token === "R2" ? 3 : values[token] ? mass : 1;
    const weight = base ** Math.cos(distance * radians);
    numerator += weight * (values[token] || 0);
    denominator += weight;
  });

  const a = numerator / denominator;
  const probability20 = 1 / (1 + 3 ** a);
  control("prefix").textContent = prefix.join("  ");
  control("mass-label").value = mass;
  control("angle-label").value = degrees + "°";
  control("head").textContent = a.toFixed(4);
  control("pick").textContent = Math.abs(a) < 1e-12 ? "Tie / 平局" : a > 0 ? "30" : "20";
  control("share").style.width = probability20 * 100 + "%";
  control("p20").textContent = "20 · " + (100 * probability20).toFixed(1) + "%";
  control("p30").textContent = "30 · " + (100 * (1 - probability20)).toFixed(1) + "%";
}

control("controls").addEventListener("input", updateManual);
control("controls").addEventListener("reset", () => requestAnimationFrame(updateManual));
updateManual();
control("manual").hidden = false;
control("lab-nav").href = "#manual";
