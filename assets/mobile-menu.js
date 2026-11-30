const menuTrigger = document.querySelector('.menu-trigger');
const menu = document.querySelector('.mobile-dialog');
const mobileViewport = matchMedia('(max-width: 820px)');

if (menuTrigger && typeof menu?.showModal === 'function') {
  menuTrigger.setAttribute('aria-haspopup', 'dialog');
  menuTrigger.setAttribute('aria-controls', menu.id);

  menuTrigger.addEventListener('click', (event) => {
    event.preventDefault();
    menu.showModal();
  });

  mobileViewport.addEventListener('change', (event) => {
    if (!event.matches && menu.open) menu.close();
  });
}
