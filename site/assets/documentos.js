/*
 * Página de documentos: abre o bloco indicado no endereço.
 * Exemplo: documentos.html#atas abre o bloco "Atas".
 */

function abrirBlocoDoEndereco() {
  const identificador = window.location.hash.slice(1); // "#atas" vira "atas"
  const bloco = document.getElementById(identificador);

  if (bloco && bloco.tagName === 'DETAILS') {
    bloco.open = true;
  }
}

abrirBlocoDoEndereco();                                       // ao abrir a página
window.addEventListener('hashchange', abrirBlocoDoEndereco);  // ao trocar pelo menu

// Se o link escolhido já está no endereço, "hashchange" não ocorre: trata o clique.
document.addEventListener('click', (evento) => {
  if (evento.target.closest('a')) {
    setTimeout(abrirBlocoDoEndereco);
  }
});
