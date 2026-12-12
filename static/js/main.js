
const $ = s => document.querySelector(s);
const nav = $('nav'), menu = $('#menu'), viewer = $('#viewer');

menu.onclick = () => menu.setAttribute('aria-expanded', nav.classList.toggle('open'));
nav.onclick = () => { nav.classList.remove('open'); menu.setAttribute('aria-expanded', false); };

document.querySelectorAll('[data-plan]').forEach(b =>
  b.onclick = () => $('#plan').value = b.dataset.plan);

document.querySelectorAll('figure img').forEach(img =>
  img.onclick = () => {
    viewer.querySelector('img').src = img.src;
    viewer.querySelector('img').alt = img.alt;
    viewer.showModal();
  });
viewer.querySelector('button').onclick = () => viewer.close();

$('#joinForm').onsubmit = async e => {
  e.preventDefault();
  const form = e.target, button = form.querySelector('button'), msg = $('#msg'), wa = $('#wa');
  button.disabled = true;
  wa.hidden = true;
  try {
    const res = await fetch(form.action, { method: 'POST', body: new FormData(form) });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error);
    msg.textContent = 'Enquiry saved. We will contact you soon.';
    wa.href = data.whatsapp;
    wa.hidden = false;
    form.reset();
  } catch (err) {
    msg.textContent = 'Could not send. Check your details and try again.';
  }
  button.disabled = false;
};

$('#bmiForm').onsubmit = e => {
  e.preventDefault();
  const bmi = $('#weight').value / ($('#height').value / 100) ** 2;
  const group = bmi < 18.5 ? 'Underweight' : bmi < 25 ? 'Healthy range' : bmi < 30 ? 'Overweight' : 'Obese range';
  $('#bmiResult').textContent = `Your BMI is ${bmi.toFixed(1)} (${group})`;
};

const spy = new IntersectionObserver(entries => entries.forEach(en => {
  if (en.isIntersecting) document.querySelectorAll('nav a').forEach(a =>
    a.classList.toggle('active', a.hash === '#' + en.target.id));
}), { rootMargin: '-40% 0px -55% 0px' });
document.querySelectorAll('section').forEach(s => spy.observe(s));
