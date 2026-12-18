const dropdown = document.querySelector('.dropdown');
const menu = document.querySelector('.mobile-dialog');
const services = menu.querySelector('details');
const mobile = matchMedia('(max-width: 820px)');

function dismissOutside(event) {
  if (!dropdown.contains(event.target)) dropdown.open = false;
}
document.addEventListener('click', dismissOutside);
document.addEventListener('focusin', dismissOutside);
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && dropdown.open) {
    dropdown.open = false;
    dropdown.querySelector('summary').focus();
  }
});

if (typeof menu.showModal === 'function') {
  document.querySelectorAll('.dock a').forEach(trigger => {
    trigger.setAttribute('aria-haspopup', 'dialog');
    trigger.setAttribute('aria-controls', menu.id);
    trigger.addEventListener('click', event => {
      event.preventDefault();
      services.open = trigger.classList.contains('shortcut');
      menu.showModal();
      menu.querySelector('.mobile-dialog-inner').scrollTop = 0;
    });
  });
  menu.addEventListener('click', event => {
    if (event.target === menu) menu.close();
  });
  mobile.addEventListener('change', () => {
    dropdown.open = false;
    if (menu.open) menu.close();
  });
}
