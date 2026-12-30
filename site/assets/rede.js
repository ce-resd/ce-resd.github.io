/*
 * Rede animada da página inicial.
 * Liga a animação e controla o botão (ícone) de pausar e retomar.
 * Sem JavaScript, o desenho fica parado. Nas demais páginas, nada acontece.
 */

const quadroRede = document.querySelector('.rede-quadro');

if (quadroRede) {
  const botaoRede = quadroRede.querySelector('.rede-botao');

  quadroRede.classList.add('animada');
  botaoRede.hidden = false;

  botaoRede.addEventListener('click', () => {
    const pausada = quadroRede.classList.toggle('pausada');
    const acao = pausada ? 'Retomar animação' : 'Pausar animação';

    botaoRede.setAttribute('aria-label', acao);
    botaoRede.title = acao;
  });
}
