# Referência de arquitetura — TUPI e ITP

> **Status:** referência arquitetural, não ADR nem roadmap aprovado.
> **Data das fontes:** 2026-11-27.
> **Escopo de evidência:** fatos atuais foram conferidos no checkout local;
> a linhagem histórica e as direções futuras vêm da conversa registrada entre
> Rodrigo Coacci, autor das bibliotecas, e Thiago Pacheco Carneiro.

## 1. Propósito e escopo

Este documento consolida, em um só lugar:

- a divisão atual de responsabilidades entre a **TUPI** e a **ITP/libitp**;
- a linhagem histórica que explica essa divisão;
- a doutrina de uso em duas camadas discutida pelo autor das bibliotecas;
- o princípio de composabilidade e isolamento de estado;
- alternativas futuras **em discussão**, sem atribuir a elas caráter de decisão.

Não é uma referência exaustiva de API nem uma especificação do formato
Interpacotes. Ele complementa, sem substituir, os documentos atuais:

- [Referência da ITP/libitp](/tgdesenv/src/proj0/u4w7/src/itp/docs/itp-low-level.md):
  formato, objetos, API e exemplo de leitura;
- [Referência da TUPI](/tgdesenv/src/proj0/u4w7/src/itp/docs/tupi-high-level.md):
  API orientada a traços, iterators, metadados e exemplos;
- [Análise de I/O da TUPI/libitp](/tgdesenv/src/proj0/u4w7/src/itp/docs/io-tupi-libitp-oportunidades.md):
  evidências e restrições de performance;
- [Named pipes](/tgdesenv/src/proj0/u4w7/src/itp/docs/itp-named-pipes.md):
  comportamento do caminho de streaming.

Ao longo do texto, **[repositório]** identifica evidência verificada no checkout
local; **[conversa]** identifica testemunho de design; **[sessão, não auditado]**
identifica informação recebida nesta sessão e não validada no código ou no PR.

## 2. Linhagem histórica

### 2.1 Da API Fortran à TUPI

**[conversa]** A implementação Fortran original foi concebida para leitura
sequencial de partições e paralelismo por partição. A leitura de um traço
**avançava o ponteiro interno**; acesso fora de ordem exigia contornos sobre uma
API cujo modelo central era sequencial.

A TUPI foi criada sobre essa API antiga para simplificar seu uso. Ao mesmo tempo,
precisava contornar limitações herdadas e preservar sua própria interface já
estabelecida. Segundo Rodrigo, a combinação entre simplificação, compatibilidade
e acúmulo posterior de casos de uso tornou a API da TUPI excessivamente ampla e
difícil de evoluir.

A manipulação de descritor e de palavras de cabeçalho era outro ponto fraco da
API antiga. Essa herança explica a recomendação, ainda repetida na conversa, de
usar a ITP diretamente em conversores genéricos — por exemplo, conversores de
SEGY — e em projetos que manipulam intensivamente o descritor.

### 2.2 Da TUPI à ITP em C

**[conversa]** Depois da criação da ITP em C, o motor interno da TUPI foi
substituído pela ITP sem que a API pública da TUPI pudesse ser redesenhada. A
ITP, portanto, incorporou a experiência acumulada tanto com a API Fortran quanto
com a TUPI.

A implementação de pipe era originalmente feita na TUPI. Com a ITP em C, pipe e
leitura aleatória passaram a ser implementados no baixo nível. O relato descreve
uma transferência de mecanismo, não a retirada da funcionalidade da camada alta.

**[repositório]** O estado atual é coerente com esse relato, embora não prove
independentemente a cronologia:

- a TUPI expõe leitura sequencial (`tupi_read`, `tupi_next_trace`), leitura
  corrente sem avanço e leitura direta (`tupi_read_direct`);
- a TUPI ainda expõe operações de pipe (`tupi_set_pipe`, `tupi_open_read_pipe`,
  `tupi_open_write_pipe`);
- a ITP expõe pipe diretamente em `itp_data_read_pipe` e
  `itp_data_write_pipe`;
- a ITP oferece acesso por posição e configuração explícita de acesso,
  incluindo `itp_segment_pread_record` para `ACCESS_RANDOM`.

## 3. Arquitetura atual

### 3.1 Camadas e responsabilidades

**[repositório]** A TUPI depende da ITP tanto na implementação quanto na
superfície pública. Seus headers incluem types ITP, e `tupi_data` mantém handles
para `itp_data_t`, `itp_descriptor_t`, `itp_partition_t` e `itp_segment_t`.
Portanto, a TUPI encapsula parcialmente a ITP, mas não a isola do consumidor.

| Camada | Responsabilidade atual | Superfície pública representativa |
|---|---|---|
| **TUPI** | API C orientada a traços e ao ciclo de vida do dado; leitura/escrita sequencial e direta; iterators sobre `tupi_data`; palavras, Layout e metadados | C ABI e bindings SWIG; headers de tipos, I/O, iterators, palavras, traços e metadados |
| **ITP/libitp** | API C de baixo nível; dado, descritor, configuração, partições, segmentos e registros; pipe; iterators com objetos próprios; I/O posicional e batch | C ABI e interfaces Fortran; headers de dados, configuração, descritor, partições, segmentos, palavras e iterators |
| **BaseGeof** | Dependência de suporte vinculada à ITP; seus detalhes não fazem parte deste documento | Dependência de link declarada na documentação da ITP e da TUPI |

**TUPI** — wrapper C de alto nível: foco em usabilidade; a ITP/libitp: foco em
desempenho e controle fino.

```mermaid
flowchart TB
    A["Aplicações de processamento"]
    F["Ferramentas, conversores e algoritmos com controle fino"]
    T["TUPI — API C de alto nível orientada a traços"]
    I["ITP / libitp — API C de baixo nível"]
    B["BaseGeof — dependência de suporte"]
    D["Diretório Interpacotes — descritor, partições e segmentos"]
    P["Named pipes — streaming entre processos"]

    A -->|"casos usuais"| T
    A -->|"também pode consumir a ITP"| I
    F -->|"descritor, batch, iterators e performance"| I
    T -->|"usa e expõe types ITP"| I
    I --> B
    I --> D
    I --> P
```

As setas indicam consumo ou uso, não um fluxo obrigatório de dados. O caminho de
pipe e o caminho em disco são alternativas de acesso; o acesso por TUPI e o
acesso direto por ITP coexistem.

### 3.2 O que é público em cada camada

**[repositório]** Na TUPI, `tupi_data` é uma struct pública que reúne descritor,
handles correntes, posições 1-based, contagens, modo de acesso, mapa de registros,
Layout e flags de iterators. Esse desenho torna o estado da navegação parte do
objeto central compartilhado pelas operações.

Na ITP, as structs complexas são opacas. O documento de design prescreve pares de
ownership — `open`/`close`, `init`/`finalize` e `new`/`free` — e headers privados
para definições internas. Os iterators são criados e liberados separadamente;
getters de iterators compostos podem devolver ponteiros internos cujo ownership
permanece no objeto proprietário.

### 3.3 Batch e acesso posicional no checkout atual

**[repositório]** A ITP deste checkout expõe:

- `itp_segment_get_records`: leitura de uma faixa de registros em um slab;
- `itp_segment_write_traces`: escrita batch de traços contíguos;
- `itp_segment_pread_record`: leitura posicional em segmento aberto com
  `ACCESS_RANDOM`;
- iterators de partição, segmento e traço, inclusive iterators compostos sobre
  todo o dado.

Não foram localizadas funções batch nos headers públicos da TUPI deste checkout.
Essa observação descreve apenas o head local consultado, não outras branches,
worktrees ou PRs.

## 4. Doutrina de uso em duas camadas

### 4.1 Regra prática

**[conversa]** A recomendação do autor é preservar duas camadas com propósitos
deliberadamente diferentes:

| Use a camada simples — hoje, a TUPI | Use a camada de **capô aberto** — a ITP |
|---|---|
| Leitura sequencial traço a traço | Manipulação intensiva de descritor e palavras |
| Aplicações usuais de processamento | Conversores genéricos e outras bibliotecas |
| Casos cobertos pelas premissas existentes | Casos incomuns, que exigem romper premissas da TUPI |
| Operações para as quais usabilidade domina | Controle explícito de batch, iterators e performance |

A guideline deve ser explícita: **se ficou complicado, mude de camada**. A
resposta não deve ser adicionar indefinidamente à camada simples parâmetros,
modos e estados para acomodar um caso que pertence ao capô aberto.

“Simples” significa **escopo funcional fixo e limitado**, não uma API incapaz nem
uma camada sem flexibilidade alguma. O desenho começa pelos casos de uso que se
decidiu atender; funcionalidades fora desse conjunto permanecem no baixo nível.

### 4.2 Anti-objetivo: abstração genérica sobre todo o baixo nível

**[conversa]** Uma camada high-level genérica e agnóstica sobre todo o baixo
nível é um anti-objetivo quando performance importa. Quanto mais genérica a
abstração, menor tende a ser o controle do consumidor sobre detalhes de I/O,
memória, ordem de acesso e composição das operações.

A camada simples pode ser genérica **somente dentro de casos triviais
delimitados**. Ela não deve esconder o baixo nível para usos complexos: batch e
iterator de segmento, por exemplo, pertencem à camada baixa. Quando necessário,
o consumidor cria uma abstração pequena e específica para o próprio problema,
compondo APIs bem definidas da ITP.

Esse modelo exige que a passagem de camada seja tratada como escolha normal de
arquitetura, não como falha do usuário da camada simples.

## 5. Estado, ownership e composabilidade

### 5.1 O problema não é existir estado

**[conversa]** O princípio formulado por Rodrigo é: o problema não é ter estado;
é ter **muito estado mutável e disjunto compartilhado**. Nesse desenho, uma
mudança aparentemente local pode invalidar invariantes mantidas por outra
operação. A meta não é eliminar todo estado mutável — inclusive a ITP possui
estado —, mas reduzir acoplamento entre estados com responsabilidades distintas.

**[repositório]** O contraste estrutural aparece nas APIs atuais:

- a TUPI concentra posição corrente, handles, contagens, mapa e flags de
  iterators em `tupi_data`;
- a ITP oferece iterators como objetos separados, com `new`/`free`, posição e
  ownership explícitos, em vez de colocar toda navegação no handle do dado.

### 5.2 Direção preferida: APIs opcionais com estado independente

**[conversa]** Um mecanismo com estado próprio pode residir na TUPI ou na ITP.
O critério não é sua localização nominal, e sim oferecê-lo como API opcional,
com objeto e estado independentes. Na conversa, `itp_segment_cache` foi citado
como exemplo hipotético: um objeto com API própria que receberia um ponteiro
para a partição. Isso é uma posição de design, não a definição de uma API
existente.

```mermaid
flowchart LR
    D["itp_data_t"]
    P["itp_partition_t"]
    I["Iterators de partição, segmento e traço — objetos separados"]
    C["Objeto hipotético de segment cache — API opcional e estado independente"]

    D --> P
    D --> I
    P --> I
    C -. "posição discutida; não é API atual" .-> P
```

O exemplo não autoriza inventar funções, campos ou semântica para esse cache.
Também não significa que toda otimização deva migrar para a ITP: a conversa
admite tanto mantê-la na TUPI quanto movê-la para o baixo nível, desde que o
estado não fique escondido e disperso no núcleo compartilhado.

### 5.3 Insumo sobre TUPI#90 — não normativo

**[sessão, não auditado]** Recebeu-se nesta sessão a informação de que o PR
`petrobrasbr-exp/tupi#90` introduz um **segment cache LRU** restrito à leitura
aleatória em disco, fora dos modos pipe e online. Também se recebeu o relato de
que uma análise de review apontou defeitos de sincronização entre o cache e
iterators e problemas de cleanup após erro.

Essas alegações não foram verificadas neste trabalho. Não se afirma aqui que o
PR esteja incorporado, que os findings sejam defeitos confirmados nem que a
solução adotada deva seguir qualquer desenho específico. O episódio é usado
somente como contexto da preocupação arquitetural com estado mutável
compartilhado, não como evidência normativa.

## 6. Direções futuras em discussão

As posições abaixo são **[conversa]**. Elas não constituem decisão do grupo de
arquitetura, ADR, compromisso de implementação ou roadmap aprovado.

### 6.1 Eventual substituição da TUPI

Rodrigo declarou preferência por abandonar gradualmente a TUPI e criar uma nova
API high-level, preferencialmente em C++, ainda usando a ITP no baixo nível. A
nova camada cobriria deliberadamente apenas casos triviais, com escopo definido
por casos de uso, enquanto os demais consumidores usariam a ITP.

Essa direção está condicionada a uma decisão externa: o grupo de arquitetura
discute se o formato Interpacotes continuará ou será substituído. Se o formato
for trocado, criar agora uma nova API sobre o formato atual pode não se justificar.

### 6.2 Alternativas diante de uma troca de formato

Foram discutidas duas alternativas, sem seleção registrada:

1. **Trocar o motor da ITP mantendo sua API**, de modo a preservar o contrato de
   baixo nível enquanto a implementação de armazenamento muda.
2. **Criar uma nova API mínima no estilo da camada simples da TUPI**, cobrindo
   somente os casos triviais escolhidos e deixando o restante na camada baixa.

Nenhuma das alternativas implica uma camada genérica que abstraia igualmente
bem todos os motores e todos os padrões de acesso. A discussão preserva a
necessidade das duas camadas e da passagem explícita para o capô aberto.

### 6.3 Levantamento da base como insumo

**[conversa]** Foi mencionado um levantamento com cerca de 200 clientes da TUPI
e cerca de 190 que também usariam a ITP, sem anexo ou censo disponibilizado
**[unverified]**. Os números não devem ser citados como inventário auditado.

A proposição associada foi levantar padrões de acesso reais para delimitar a API
simples e medir sua cobertura. Tal censo também esclareceria por que clientes
precisam atravessar a TUPI para consumir a ITP. A interpretação de Rodrigo para
esse cruzamento é a encapsulação incompleta da TUPI; a existência de types ITP
nos headers públicos da TUPI confirma a exposição, mas não a distribuição de
clientes alegada.

## 7. Fatos verificados versus posições de design

| Afirmação | Evidência e grau |
|---|---|
| TUPI depende da ITP e expõe types/handles ITP em sua API pública | **[repositório]** headers públicos da TUPI listados na §8 |
| TUPI concentra navegação e outras informações mutáveis em `tupi_data` | **[repositório]** definição pública no header de tipos listado na §8 |
| ITP usa structs complexas opacas e pares explícitos de ownership | **[repositório]** documento de design e headers públicos listados na §8 |
| ITP possui iterators separados e APIs batch/posicionais | **[repositório]** headers de iterator e segmento e histórico de mudanças listados na §8 |
| Pipe está disponível atualmente nas duas camadas | **[repositório]** headers públicos de dados da ITP e I/O da TUPI listados na §8 |
| TUPI nasceu sobre a API Fortran; depois trocou seu motor pela ITP | **[conversa]** testemunho do autor; não validado historicamente no checkout |
| Pipe foi implementado primeiro na TUPI e depois no baixo nível | **[conversa]** o código confirma o estado atual, não a ordem histórica |
| Casos triviais pertencem à camada simples; casos complexos exigem mudança de camada | **[conversa]** doutrina recomendada, coerente com a restrição de uso na documentação pública da TUPI listada na §8 |
| Cache e mecanismos semelhantes devem ter API opcional e estado independente | **[conversa]** direção preferida; `itp_segment_cache` não é API pública atual |
| Substituição da TUPI por nova API C++ mínima | **[conversa]** alternativa futura em discussão, não decisão |
| TUPI#90 e os findings de review sobre cache | **[sessão, não auditado]** sem validação de diff, testes ou estado do PR |
| Quantidades de clientes TUPI/ITP | **[conversa] [unverified]** sem censo anexado |

## 8. Arquivos consultados

### Fonte primária de design

- `/tgdesenv/src/proj0/u4w7/.orquestra/pipeline/conversa-rodrigo-itp-tupi-20261127.txt`

### Documentação existente do ecossistema

- `/tgdesenv/src/proj0/u4w7/src/itp/docs/README.md`
- `/tgdesenv/src/proj0/u4w7/src/itp/docs/itp-low-level.md`
- `/tgdesenv/src/proj0/u4w7/src/itp/docs/tupi-high-level.md`
- `/tgdesenv/src/proj0/u4w7/src/itp/docs/io-tupi-libitp-oportunidades.md`
- `/tgdesenv/src/proj0/u4w7/src/itp/tupi/Docs/resumo_técnico/03_arquitetura.md`

### ITP/libitp

- `/tgdesenv/src/proj0/u4w7/src/itp/itp/README.md`
- `/tgdesenv/src/proj0/u4w7/src/itp/itp/CHANGELOG.md`
- `/tgdesenv/src/proj0/u4w7/src/itp/itp/Docs/Design.md`
- `/tgdesenv/src/proj0/u4w7/src/itp/itp/Includes/itp/data.h`
- `/tgdesenv/src/proj0/u4w7/src/itp/itp/Includes/itp/data_trace_iterator.h`
- `/tgdesenv/src/proj0/u4w7/src/itp/itp/Includes/itp/segment.h`

### TUPI

- `/tgdesenv/src/proj0/u4w7/src/itp/tupi/README.md`
- `/tgdesenv/src/proj0/u4w7/src/itp/tupi/Includes/tupi/tupi.h`
- `/tgdesenv/src/proj0/u4w7/src/itp/tupi/Includes/tupi/tupi_types.h`
- `/tgdesenv/src/proj0/u4w7/src/itp/tupi/Includes/tupi/tupi_io.h`
- `/tgdesenv/src/proj0/u4w7/src/itp/tupi/Includes/tupi/tupi_iterator.h`
