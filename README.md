# O teorema de Dilma Rousseff

*Uma formalização lógica e em teoria dos jogos da perda universal*

[![Verificação matemática](https://github.com/ozsp12/teorema_roussef/actions/workflows/verify.yml/badge.svg)](https://github.com/ozsp12/teorema_roussef/actions/workflows/verify.yml)

> “Não acho que quem ganhar ou quem perder, nem quem ganhar nem perder, vai ganhar ou perder. Vai todo mundo perder.”
>
> — Dilma Rousseff, 29 de setembro de 2010. [Registro audiovisual e transcrição na descrição do vídeo (Poder360)](https://www.youtube.com/watch?v=fVZywErGTc8).

## Resumo

Este trabalho investiga as condições matemáticas sob as quais todos os participantes de um conflito experimentam uma perda de utilidade relativamente a um estado de referência. Motivado por uma declaração de Dilma Rousseff de 29 de setembro de 2010, o estudo desenvolve uma formalização em lógica de predicados e teoria dos jogos, estabelece condições necessárias e suficientes para a perda universal e analisa um jogo simétrico de coordenação. A metodologia combina demonstrações analíticas, verificação simbólica por satisfatibilidade em aritmética linear real (LRA) e especificações formais em Lean 4. A denominação do teorema é didática; os resultados dizem respeito aos modelos matemáticos propostos, não à validade empírica da declaração original.

**Palavras-chave:** lógica matemática; teoria dos jogos; equilíbrio de Nash; dominância de risco; verificação formal; Lean 4.

## Manuscrito

Osvaldo L. Santos-Pereira. *O teorema de Dilma Rousseff: uma formalização lógica e em teoria dos jogos da perda universal, com verificação simbólica em SymPy e verificação formal em Lean 4*.

[Artigo em PDF](paper/teorema_dilma_rousseff_v7.pdf) · [Código-fonte LaTeX](paper/teorema_dilma_rousseff_v7.tex)

## Resultados teóricos

Sejam $a\geq 0$ a recompensa bruta pela vitória e $c$ o custo comum. Para o conjunto de resultados $\mathcal{R}=\{V,E,D\}$, define-se

$$
U(V)=a-c,\qquad U(E)=-c,\qquad U(D)=-a-c.
$$

A condição necessária e suficiente para a perda universal é

$$
\forall r\in\mathcal{R},\quad U(r)<0
\iff c>a.
$$

Analogamente, a ausência de utilidade positiva equivale a $c\geq a$. Uma soma de pagamentos negativa, isoladamente, não implica perda individual universal.

No jogo simétrico de escalada, sob a hipótese $c>a>0$, os equilíbrios puros estritos $(N,N)$ e $(E,E)$ constituem uma estrutura de coordenação do tipo caça ao cervo [1–3]. A não confrontação domina a escalada no sentido de Pareto. O equilíbrio completamente misto é caracterizado por

$$
q_* = 1-\frac{a}{c},
\qquad
\pi_*=-\frac{c^2-a^2}{c}.
$$

A dominância de risco favorece $(E,E)$ quando $a<c<2a$ e $(N,N)$ quando $c>2a$. Em $c=2a$, não há dominância estrita.

## Organização do repositório

| Diretório | Conteúdo |
| :--- | :--- |
| [`src/`](src/) | Demonstrações em Lean, verificações simbólicas e scripts de reprodução e auditoria. |
| [`assets/`](assets/) | Diagramas e representações gráficas do modelo. |
| [`results/`](results/) | Resultados computacionais em CSV e registros de execução. |
| [`paper/`](paper/) | Manuscrito completo em PDF e código-fonte LaTeX. |

## Verificação computacional

A verificação simbólica utiliza SymPy 1.14.0. Foram registradas quinze consultas distintas: duas satisfatíveis (SAT) e treze insatisfatíveis (UNSAT), de acordo com os resultados esperados. A reprodução dos resultados é realizada a partir da raiz do repositório:

```sh
python -m pip install -r requirements.txt
python src/reproduzir.py
```

O código Lean contém sete teoremas e comandos de inspeção das dependências axiomáticas. O ambiente utiliza Lean e Mathlib 4.19.0 [4–5]. Com [Elan](https://github.com/leanprover/elan) instalado, a compilação e a auditoria podem ser executadas em um terminal Bash:

```sh
lake update
lake exe cache get
lake build
set -o pipefail
lake env lean -DwarningAsError=true src/DilmaRousseff.lean | tee lean.log
python src/auditar_lean.py lean.log
```

A verificação em LRA [6] não certifica a contagem de equilíbrios puros nem a unicidade do equilíbrio misto. As declarações Lean abrangem as desigualdades de melhor resposta, sem formalizar integralmente o conceito de equilíbrio de Nash. A certificação formal deve ser avaliada pelos registros de execução do Lean e da auditoria axiomática.

[Resultados simbólicos](results/consultas_lra.csv) · [Registro de execução](results/verificacao_dilma_v2.log) · [Integração contínua](https://github.com/ozsp12/teorema_roussef/actions)

## Referências

[1] Nash, J. F. (1950). Equilibrium points in n-person games. *Proceedings of the National Academy of Sciences*, 36(1), 48–49. [DOI: 10.1073/pnas.36.1.48](https://doi.org/10.1073/pnas.36.1.48).

[2] Harsanyi, J. C.; Selten, R. (1988). *A General Theory of Equilibrium Selection in Games*. MIT Press.

[3] Skyrms, B. (2004). *The Stag Hunt and the Evolution of Social Structure*. Cambridge University Press. [DOI: 10.1017/CBO9781139165228](https://doi.org/10.1017/CBO9781139165228).

[4] The mathlib Community (2020). The Lean mathematical library. *Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs*, 367–381. [DOI: 10.1145/3372885.3373824](https://doi.org/10.1145/3372885.3373824).

[5] Avigad, J.; Massot, P. *Mathematics in Lean*. [Texto online](https://leanprover-community.github.io/mathematics_in_lean/).

[6] SymPy. *Logic Module*. [Documentação](https://docs.sympy.org/latest/modules/logic.html).

## Sobre o autor

**Dr. Osvaldo L. Santos-Pereira**

Instituto de Física, Universidade Federal do Rio de Janeiro (UFRJ), Rio de Janeiro, Brasil.

<a href="mailto:olsp@if.ufrj.br">✉</a> **E-mail:** [olsp@if.ufrj.br](mailto:olsp@if.ufrj.br)  
<a href="https://ozsp12.github.io/">🌐</a> **Página acadêmica:** [https://ozsp12.github.io/](https://ozsp12.github.io/)  
<a href="http://lattes.cnpq.br/6730251976463283">🎓</a> **Lattes:** [http://lattes.cnpq.br/6730251976463283](http://lattes.cnpq.br/6730251976463283)  
<a href="https://orcid.org/0000-0003-2231-517X"><img src="https://cdn.simpleicons.org/orcid/A6CE39" height="22" alt="ORCID" align="absmiddle"></a> **ORCID:** [https://orcid.org/0000-0003-2231-517X](https://orcid.org/0000-0003-2231-517X)  
<a href="https://scholar.google.com/citations?user=HIZp0X8AAAAJ&amp;hl=en"><img src="https://cdn.simpleicons.org/googlescholar/4285F4" height="22" alt="Google Scholar" align="absmiddle"></a> **Google Scholar:** [https://scholar.google.com/citations?user=HIZp0X8AAAAJ&hl=en](https://scholar.google.com/citations?user=HIZp0X8AAAAJ&hl=en)  
<a href="https://www.researchgate.net/profile/Osvaldo-Santos-Pereira"><img src="https://cdn.simpleicons.org/researchgate/00CCBB" height="22" alt="ResearchGate" align="absmiddle"></a> **ResearchGate:** [https://www.researchgate.net/profile/Osvaldo-Santos-Pereira](https://www.researchgate.net/profile/Osvaldo-Santos-Pereira)  
<a href="https://github.com/ozsp12"><img src="https://cdn.simpleicons.org/github/888888" height="22" alt="GitHub" align="absmiddle"></a> **GitHub:** [https://github.com/ozsp12](https://github.com/ozsp12)  
<a href="https://br.linkedin.com/in/ozsp12">in</a> **LinkedIn:** [https://br.linkedin.com/in/ozsp12](https://br.linkedin.com/in/ozsp12)  
<a href="https://substack.com/@olsp1982"><img src="https://cdn.simpleicons.org/substack/FF6719" height="22" alt="Substack" align="absmiddle"></a> **Substack:** [https://substack.com/@olsp1982](https://substack.com/@olsp1982)  
<a href="https://medium.com/@ozsp12"><img src="https://cdn.simpleicons.org/medium/888888" height="22" alt="Medium" align="absmiddle"></a> **Medium:** [https://medium.com/@ozsp12](https://medium.com/@ozsp12)  
<a href="https://www.youtube.com/@ozlsp12"><img src="https://cdn.simpleicons.org/youtube/FF0000" height="22" alt="YouTube" align="absmiddle"></a> **YouTube (Educacional):** [https://www.youtube.com/@ozlsp12](https://www.youtube.com/@ozlsp12)  
<a href="https://www.youtube.com/@olsp1982"><img src="https://cdn.simpleicons.org/youtube/FF0000" height="22" alt="YouTube" align="absmiddle"></a> **YouTube (Pesquisa):** [https://www.youtube.com/@olsp1982](https://www.youtube.com/@olsp1982)  
<a href="https://x.com/ozsp12"><img src="https://cdn.simpleicons.org/x/888888" height="22" alt="X" align="absmiddle"></a> **X:** [https://x.com/ozsp12](https://x.com/ozsp12)
