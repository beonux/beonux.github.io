const sample = document.getElementById('sample');
const cases = document.querySelector('.case-proof');
const weight = document.getElementById('weight');
const size = document.getElementById('size');
const cut = document.getElementById('cut');
const slant = document.getElementById('slant');

function applyType() {
  for (const element of [sample, cases]) {
    element.style.fontSize = size.value + 'px';
    element.style.fontFamily = cut.value;
    element.style.fontStyle = slant.value;
    element.style.fontWeight = weight.value;
  }
  document.getElementById('value').value = weight.value;
}
weight.addEventListener('input', applyType);
for (const control of [size, cut, slant]) control.addEventListener('change', applyType);
applyType();
