void Particao(Indice esq, Indice dir, Indice *i, Indice *j) {
  TipoChave pivo;
  i = esq;
  j = dir;
  pivo = A[(esq + dir) / 2].chave; // obtem o pivo
  do {
    while (A[i].chave < pivo)
      i++;
    while (A[j].chave > pivo)
      j--;
    if (i <= j) {
      Troca(A[i], A[j]);
      i++;
      j--;
    }
  } while (i <= j);
}