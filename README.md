# O teorema de Dilma Rousseff

[![Verificação matemática](https://github.com/ozsp12/teorema_roussef/actions/workflows/verify.yml/badge.svg)](https://github.com/ozsp12/teorema_roussef/actions/workflows/verify.yml)

Uma formalização lógica e em teoria dos jogos da perda universal, com verificação simbólica e especificação em Lean 4.

Este projeto educacional toma como motivação uma declaração de Dilma Rousseff, proferida em 29 de setembro de 2010, e investiga modelos matemáticos nos quais todos os participantes de um conflito podem ter utilidade líquida negativa, inclusive o vencedor. A denominação do teorema é uma convenção didática; os resultados são condicionais às hipóteses do modelo, não uma demonstração empírica da declaração política original.

## Resultados matemáticos

Sejam a ≥ 0 a recompensa bruta pela vitória e c o custo comum. As utilidades de vitória, empate e derrota são, respectivamente, a − c, −c e −a − c.

- Todos os resultados têm utilidade estritamente negativa se, e somente se, c > a.
- Nenhum resultado tem utilidade positiva se, e somente se, c ≥ a.
- Uma soma de pagamentos negativa não implica perda individual universal.
- No jogo simétrico de escalada, para c > a > 0, existem dois equilíbrios puros estritos: (N,N) e (E,E). O primeiro domina o segundo no sentido de Pareto. O jogo é uma caça ao cervo, não um dilema do prisioneiro.
- O equilíbrio completamente misto tem probabilidade de escalada q* = 1 − a/c e utilidade esperada individual −(c² − a²)/c.
- (E,E) domina pelo risco se a < c < 2a; (N,N) domina pelo risco se c > 2a. Em c = 2a não há dominância estrita.

![Regimes de utilidade](assets/regimes_utilidade.svg)

![Dominância de risco](assets/dominancia_risco.svg)

![Equilíbrio misto](assets/equilibrio_misto.svg)

## Organização do repositório

| Local | Conteúdo |
| --- | --- |
| [`src/`](src/) | Código SymPy original da versão 2, sete declarações Lean, reprodução dos resultados e auditoria axiomática. |
| [`assets/`](assets/) | Diagramas matemáticos em SVG, fontes vetoriais editáveis. |
| [`results/`](results/) | Log real da execução e tabela CSV das quinze consultas. |
| [`paper/`](paper/) | Pasta reservada para o manuscrito; publicação do PDF e do LaTeX ainda não autorizada. |
| `lean-toolchain`, `lakefile.toml` | Versões do Lean 4 e Mathlib. |
| `requirements.txt` | Dependência Python fixada. |
| [`.github/workflows/verify.yml`](.github/workflows/verify.yml) | Integração contínua com jobs independentes para SymPy e Lean. |

## Reprodução dos testes

Requisitos: Python 3.11 ou superior. A execução simbólica usa SymPy 1.14.0, com consultas de satisfatibilidade em aritmética linear real (LRA).

```sh
python -m pip install -r requirements.txt
python src/verificacao_dilma_v2.py
python src/reproduzir.py
```

O último comando reexecuta o script e grava o log e a tabela CSV. A versão 2 foi efetivamente reexecutada, com **15/15 consultas aprovadas**: 2 SAT e 13 UNSAT, conforme os resultados esperados. As consultas SAT não retornam necessariamente uma testemunha numérica real. A distinção estrutural das fórmulas não implica independência lógica.

[Log de execução](results/verificacao_dilma_v2.log) · [Resultados CSV](results/consultas_lra.csv)

### Verificação formal em Lean

Instale [Elan](https://github.com/leanprover/elan) para utilizar a versão de Lean especificada em `lean-toolchain`. A partir da raiz:

```sh
lake update
lake exe cache get
lake build
lake env lean -DwarningAsError=true src/DilmaRousseff.lean
```

O arquivo [DilmaRousseff.lean](src/DilmaRousseff.lean) contém sete declarações e comandos `#print axioms`. O utilitário [auditar_lean.py](src/auditar_lean.py) recebe um log da execução direta do Lean, exige as sete declarações e rejeita dependências axiomáticas fora da lista clássica permitida (propext, Classical.choice, Quot.sound).

```sh
set -o pipefail
lake env lean -DwarningAsError=true src/DilmaRousseff.lean | tee lean.log
python src/auditar_lean.py lean.log
```

A aprovação formal depende da execução efetiva do Lean; não deve ser confundida com a aprovação do SymPy. Consulte os [GitHub Actions](https://github.com/ozsp12/teorema_roussef/actions) para acompanhar o estado dos testes automatizados.

### Escopo da verificação

| Resultado | Lean (declaração) | SymPy (consulta) |
| --- | --- | --- |
| Contradição literal | literal_contradiction | — |
| Perda universal estrita | all_lose_iff | 02–05 |
| Ausência de ganho | no_winner_iff | 06–07, 12–13 |
| Critério de perda geral | bounded_loss | 10 |
| Soma negativa e ganho individual | negative_sum_counterexample | 08 |
| Soma do conflito | — | 09 |
| Desigualdades de melhor resposta | best_response_inequalities | 02, 11 |
| Limiar de risco | risk_dominance_threshold | 14–15 |

A consulta 01 confirma a consistência das hipóteses. O código Lean formaliza desigualdades de melhor resposta, mas não a definição completa de equilíbrio de Nash. As quinze consultas LRA não certificam a contagem exata de equilíbrios nem a unicidade do equilíbrio misto, cuja derivação envolve o produto cq. Os gráficos ilustram resultados analíticos, não dados observacionais.

## Referências fundamentais

- Nash, J. F. (1950). Equilibrium points in n-person games. *PNAS*, 36(1), 48–49. [DOI](https://doi.org/10.1073/pnas.36.1.48).
- Harsanyi, J. C.; Selten, R. (1988). *A General Theory of Equilibrium Selection in Games*. MIT Press.
- Skyrms, B. (2004). *The Stag Hunt and the Evolution of Social Structure*. Cambridge University Press. [DOI](https://doi.org/10.1017/CBO9781139165228).
- The mathlib Community (2020). The Lean mathematical library. CPP. [DOI](https://doi.org/10.1145/3372885.3373824).
- [Mathematics in Lean](https://leanprover-community.github.io/mathematics_in_lean/).
- [SymPy — lógica e satisfatibilidade](https://docs.sympy.org/latest/modules/logic.html).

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
