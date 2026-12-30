/*
 * Menu principal.
 * - Em telas pequenas, o botão "Menu" mostra ou esconde a navegação.
 * - "Eventos" e "Documentos" abrem submenus.
 * - Esc ou um clique fora fecha o que estiver aberto.
 * Sem JavaScript, o menu aparece inteiro e continua utilizável.
 */

document.documentElement.classList.add('js'); // o CSS só recolhe o menu se houver JS

const menu = document.getElementById('menu');
const botaoMenu = document.querySelector('.botao-menu');
const botoesSubmenu = Array.from(menu.querySelectorAll('button'));

const estaAberto = (botao) => botao.getAttribute('aria-expanded') === 'true';

function definirAberto(botao, aberto) {
  botao.setAttribute('aria-expanded', aberto);
}

function alternarMenu(aberto) {
  definirAberto(botaoMenu, aberto);
  menu.classList.toggle('aberto', aberto);
}

function fecharSubmenus(exceto) {
  botoesSubmenu
    .filter((botao) => botao !== exceto)
    .forEach((botao) => definirAberto(botao, false));
}

botaoMenu.addEventListener('click', () => alternarMenu(!estaAberto(botaoMenu)));

botoesSubmenu.forEach((botao) => {
  botao.addEventListener('click', () => {
    fecharSubmenus(botao);
    definirAberto(botao, !estaAberto(botao));
  });
});

// Ao escolher um link, fecha tudo (útil para links da própria página).
menu.addEventListener('click', (evento) => {
  if (evento.target.closest('a')) {
    fecharSubmenus();
    alternarMenu(false);
  }
});

// Clique fora do menu fecha os submenus.
document.addEventListener('click', (evento) => {
  if (!evento.target.closest('#menu')) fecharSubmenus();
});

// Navegação por teclado: ao sair de um item com Tab, o submenu dele se fecha.
botoesSubmenu.forEach((botao) => {
  const item = botao.parentElement;
  item.addEventListener('focusout', (evento) => {
    if (evento.relatedTarget && !item.contains(evento.relatedTarget)) {
      definirAberto(botao, false);
    }
  });
});

// Esc fecha o submenu aberto ou, se não houver, o menu do celular.
document.addEventListener('keydown', (evento) => {
  if (evento.key !== 'Escape') return;

  const submenuAberto = botoesSubmenu.find(estaAberto);
  if (submenuAberto) {
    definirAberto(submenuAberto, false);
    submenuAberto.focus();
  } else if (estaAberto(botaoMenu)) {
    alternarMenu(false);
    botaoMenu.focus();
  }
});
