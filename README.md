<div align="center">

<img src="docs/images/logo.svg" width="88" alt="Gestão de Advertências" />

# Gestão de Advertências

**Lance, cobre e dê baixa nas advertências sem sair do teclado.**

Aplicação local para acompanhar as advertências enviadas aos setores e filiais:
lançamento rápido como no Excel, filtros iguais aos do Excel, cobrança por filial
e baixa quando o documento assinado volta. Tudo num único arquivo `.html`, sem
servidor e sem banco de dados.

![HTML5](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=fff)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=000)
![CSS](https://img.shields.io/badge/CSS-1572B6?logo=css&logoColor=fff)
![File System Access API](https://img.shields.io/badge/File_System_Access_API-4285F4?logo=googlechrome&logoColor=fff)
![SheetJS](https://img.shields.io/badge/SheetJS-217346?logo=microsoftexcel&logoColor=fff)
![Edge](https://img.shields.io/badge/Edge_%7C_Chrome-0078D7?logo=microsoftedge&logoColor=fff)

<img src="docs/images/tela-principal.png" alt="Tela principal com as advertências" width="100%" />

</div>

---

## Sumário

- [O que é](#o-que-é)
- [Destaques](#destaques)
- [Galeria](#galeria)
- [Como funciona](#como-funciona)
- [Regras e segurança dos dados](#regras-e-segurança-dos-dados)
- [Experimente em 1 minuto (demonstração)](#experimente-em-1-minuto-demonstração)
- [Uso no dia a dia](#uso-no-dia-a-dia)
- [Base de funcionários](#base-de-funcionários)
- [Estrutura do projeto](#estrutura-do-projeto)

---

## O que é

Substitui a planilha de controle de advertências mantendo o que ela tinha de bom:
os dados ficam **num arquivo seu, numa pasta sua**, e nada depende de internet,
servidor ou banco.

O uso se resume a dois movimentos:

| Movimento | Como |
|---|---|
| **Lançar** uma advertência nova | Linha verde no topo da tabela: digita, `Tab`, `Tab`… `Enter` |
| **Consultar e dar baixa** | Filtra pela filial, cobra, e quando o documento assinado volta, exclui a linha |

---

## Destaques

### ⌨️ Lançamento no ritmo do Excel

- A linha de lançamento fica fixa logo abaixo do cabeçalho. `Tab` passa para o
  próximo campo, `Enter` lança, `Esc` limpa.
- **Empresa, Nome, Setor, Função e Filial vêm sozinhos pela chapa**, como um
  PROCV na planilha de funcionários.
- **Autocompletar igual ao do Excel:** ao digitar "Ga", o campo já completa
  "Garagem" com base no que você já lançou. `↓` abre a lista de sugestões.
- Em ADF e Físico, `s` vira **Sim** e `n` vira **Não**.
- A data aceita `2/9`, `0209`, `02/09/26` ou `h` (hoje). Data futura é recusada.
- Lançamento com a mesma chapa, data e motivo de um já existente pede um segundo
  `Enter` para confirmar.

<img src="docs/images/lancamento.png" alt="Linha de lançamento com autocompletar" width="100%" />

### 🔎 Filtros iguais aos do Excel

Todo cabeçalho tem o mesmo menu do Excel: classificar, pesquisar, **(Selecionar
tudo)** e marcar valores específicos, com a contagem de cada um. Os valores
listados respeitam os filtros das outras colunas, e a pesquisa marca só os
resultados encontrados.

<img src="docs/images/filtro.png" alt="Menu de filtro da coluna Filial" width="100%" />

### 📣 Cobrança por filial

- **Atrasadas por filial** mostra quantas estão atrasadas em cada filial. Um
  clique filtra a filial; outro clique tira o filtro.
- **Cobrei hoje** acrescenta `Cobrado em 26/11` no Obs de todas as linhas
  exibidas. Se o Obs já tiver algo, entra depois de uma vírgula. Não repete se a
  cobrança do dia já estiver lá.
- **Copiar tabela** copia as linhas exibidas como **tabela formatada**, pronta
  para colar no e-mail com `Ctrl+V`, no mesmo visual da planilha antiga.

<img src="docs/images/cobranca.png" alt="Filial selecionada com cobrança registrada" width="100%" />

<img src="docs/images/tabela-email.png" alt="Tabela colada no e-mail" width="100%" />

### 🗑️ Baixa com desfazer

- Clique no **número da linha** para selecioná-la (`Shift` e `Ctrl` para várias).
  Uma lixeira aparece no canto da célula: clicou, excluiu. `Del` também funciona.
- Uma notificação no canto da tela avisa **"Excluindo…"** por 10 segundos, com
  **Desfazer** e uma barra mostrando o tempo. Com o mouse em cima, o tempo para.
  `Ctrl+Z` desfaz a última ação.
- **Nada é apagado de verdade:** a linha some da tela e fica guardada no arquivo
  com a data do retorno.

<table>
  <tr>
    <td width="50%"><img src="docs/images/lixeira.png" alt="Lixeira no canto da célula da linha selecionada" /><br /><sub>Lixeira no canto da linha selecionada</sub></td>
    <td width="50%"><img src="docs/images/exclusao.png" alt="Notificação de exclusão com desfazer" /><br /><sub>Notificação com desfazer e barra de tempo</sub></td>
  </tr>
</table>

### ⏱️ Prazo ajustável

**Atrasado após X dias** define quando uma advertência vira atrasada. Ao mudar o
número, as linhas que trocam de situação mudam de cor numa onda, de cima para
baixo. Dias pendentes é sempre hoje menos a data de envio.

<img src="docs/images/prazo.png" alt="Status recalculado ao mudar o prazo" width="100%" />

---

## Galeria

<table>
  <tr>
    <td width="50%"><img src="docs/images/lancamento.png" alt="Lançamento" /><br /><sub>Lançamento com autocompletar e dados puxados pela chapa</sub></td>
    <td width="50%"><img src="docs/images/filtro.png" alt="Filtro" /><br /><sub>Filtro com pesquisa e seleção de valores</sub></td>
  </tr>
  <tr>
    <td width="50%"><img src="docs/images/cobranca.png" alt="Cobrança" /><br /><sub>Filial selecionada: Cobrei hoje e Copiar tabela</sub></td>
    <td width="50%"><img src="docs/images/prazo.png" alt="Prazo" /><br /><sub>Prazo ajustável e status recalculado</sub></td>
  </tr>
</table>

<sub>Todas as imagens usam nomes e chapas fictícios.</sub>

---

## Como funciona

**Stack:** um único `index.html` com HTML, CSS e JavaScript puros, sem build e sem
dependências instaladas. Os dados são gravados com a **File System Access API**
do Edge e do Chrome. A exportação `.xlsx` usa o **SheetJS**, carregado só no
momento da exportação.

### Do lançamento ao arquivo

```mermaid
sequenceDiagram
    autonumber
    actor U as Você
    participant A as index.html
    participant P as Pasta de dados

    U->>A: abre o index.html no Edge
    A->>P: lê advertencias.json
    A->>P: grava cópia em backup/
    U->>A: lança, edita, cobra ou exclui
    A->>P: confere se o arquivo não mudou por fora
    A->>P: grava advertencias.json (cópia temporária → troca)
    A-->>U: "Salvo às 14:32"
```

### A pasta de dados

```mermaid
flowchart LR
    APP["index.html"] -->|cada alteração| JSON[("advertencias.json")]
    APP -->|ao abrir| BK["backup/<br/>últimos 30 dias"]
    APP -->|Exportar .xlsx| EX["exportacoes/<br/>planilhas"]
```

| Item | Conteúdo |
|---|---|
| `advertencias.json` | Todos os registros, inclusive os que já retornaram (com a data do retorno) |
| `backup/` | Uma cópia a cada abertura do app. Guarda os últimos 30 dias, até 3 cópias por dia |
| `exportacoes/` | Planilhas geradas pelo botão **Exportar .xlsx**, com a coluna "Retornou em" |
| `funcionarios.csv` | Base de funcionários, gerada pela [automação](#base-de-funcionários) |

### Dados

```json
{
  "app": "gestao-advertencias",
  "versao": 1,
  "prazo": 15,
  "atualizado": "2026-11-26T17:32:10.000Z",
  "registros": [
    {
      "id": 1,
      "data": "2026-09-02",
      "chapa": "92587",
      "local": "Garagem",
      "adf": "Não",
      "tipo": "escrita",
      "motivo": "dirigir com celular",
      "quem": "Murilo",
      "recebeu": "Email",
      "mandou": "Email",
      "fisico": "Não",
      "obs": "Cobrei 02/10 e 29/10, Cobrado em 26/11",
      "retornou": "2026-11-26"
    }
  ]
}
```

Empresa, Nome, Setor, Função e Filial **não são gravados**: vêm sempre do
`funcionarios.csv` pela chapa, como um PROCV. Dias pendentes e Status são
calculados na hora.

---

## Regras e segurança dos dados

| Regra | Como é garantida |
|---|---|
| Salvamento automático | Cada lançamento, edição, cobrança, exclusão ou mudança de prazo grava o arquivo em até 0,25 s |
| Sem arquivo corrompido por queda de energia | O navegador grava numa cópia temporária e só depois substitui o arquivo |
| Arquivo danificado nunca é sobrescrito | Se o JSON não abre, o app não grava nada e avisa para restaurar do `backup/` |
| Sem sobrescrever alterações de fora | Antes de gravar, confere se o arquivo mudou (outra aba, outro PC, OneDrive); se mudou, pausa e pede para recarregar |
| Uma aba só | Avisa se o app já estiver aberto em outra aba |
| Nada some sem querer | Exclusão vira registro de retorno; 10 s para desfazer; aviso ao fechar com algo não salvo |
| Backup | Cópia datada a cada abertura, com limpeza automática das antigas |

> [!NOTE]
> Os dados ficam só na pasta que você escolher. Colocar a pasta no OneDrive dá,
> de graça, o histórico de versões dele além do `backup/` do app.

---

## Experimente em 1 minuto (demonstração)

1. Baixe o `index.html`.
2. Abra com duplo clique no **Edge** ou no **Chrome**.

Sem escolher uma pasta, o app abre em **modo demonstração**, com advertências
fictícias e nada sendo salvo. Qualquer chapa de 3 a 6 dígitos gera um
funcionário fictício; a `92587` traz o **NOME DA SILVA**.

---

## Uso no dia a dia

1. Abra o `index.html` no Edge ou no Chrome.
2. Clique em **Escolher pasta de dados** e escolha onde os dados vão ficar
   (pode ser uma pasta do OneDrive). Isso é feito uma vez só: na primeira vez,
   o app cria o `advertencias.json` vazio.
3. Configure e rode a [automação da base de funcionários](#base-de-funcionários)
   para gerar o `funcionarios.csv` nessa pasta.
4. Nas próximas vezes ele reconecta sozinho. Se o navegador pedir permissão de
   novo, clique em **Reconectar pasta** e permita.

| Atalho | Ação |
|---|---|
| `Tab` / `Shift+Tab` | Próximo / campo anterior no lançamento |
| `Enter` | Lança a advertência (ou confirma uma edição) |
| `Esc` | Limpa a linha de lançamento |
| `↓` / `↑` | Abre e navega nas sugestões |
| Duplo clique | Edita a célula |
| Clique no nº | Seleciona a linha (`Shift`/`Ctrl` para várias) |
| `Del` | Exclui as linhas selecionadas |
| `Ctrl+Z` | Desfaz a última exclusão ou cobrança |
| `Ctrl+F` | Busca |
| `Ctrl+A` | Seleciona todas as linhas exibidas |

> [!TIP]
> A exportação `.xlsx` precisa de internet no momento do clique, para carregar o
> SheetJS. Todo o resto funciona offline.

---

## Base de funcionários

A pasta [`automacao/`](automacao/) consulta o banco do sistema da empresa e grava
o `funcionarios.csv` na pasta de dados. O app percebe o arquivo novo em até
5 segundos e atualiza nomes, setores e filiais sozinho, sem recarregar.

```mermaid
sequenceDiagram
    autonumber
    actor U as Você
    participant BAT as Atualizar funcionarios.bat
    participant DB as Banco da empresa
    participant P as Pasta de dados
    participant A as index.html

    U->>BAT: duplo clique
    BAT->>DB: roda funcionarios.sql
    DB-->>BAT: chapa, empresa, nome, setor, função, filial
    BAT->>P: grava funcionarios.csv (temporário → troca)
    A->>P: confere a cada 5 s
    A-->>U: "Base: 1.234 funcionários · 26/11 14:00"
```

### Configurar (uma vez)

1. Instale o **Python 3** e o driver: `py -m pip install pyodbc`. O
   **ODBC Driver 17 for SQL Server** precisa estar instalado.
2. Copie `automacao/config.exemplo.ini` para `automacao/config.ini` e preencha a
   conexão do banco e a **mesma pasta de dados** escolhida no app.
3. Edite `automacao/funcionarios.sql` com as tabelas e campos do sistema. A
   consulta precisa retornar estas seis colunas, com estes nomes:

| Coluna | Conteúdo |
|---|---|
| `CHAPA` | Matrícula |
| `EMPRESA` | Empresa |
| `NOME` | Nome do funcionário |
| `SETOR` | Setor |
| `FUNCAO` | Função |
| `FILIAL` | Filial |

### Atualizar

Duplo clique em **`Atualizar funcionarios.bat`**. Cada execução fica registrada
em `automacao/atualizacao.log`.

| Situação | O que acontece |
|---|---|
| Deu certo | `funcionarios.csv` substituído e o app atualiza sozinho |
| Erro de conexão, consulta ou coluna faltando | Mensagem na tela, registro no log, **arquivo anterior mantido** |
| Consulta sem nenhum funcionário | Nada é gravado, **arquivo anterior mantido** |
| Chapa repetida | Fica a primeira; o log informa quantas foram ignoradas |
| `funcionarios.csv` aberto em outro programa | Tenta por 5 s; se não conseguir, mantém o anterior |

No app:

- Chapa que não está na base aparece como **#N/D** nas colunas automáticas e não
  pode ser lançada.
- Zeros à esquerda são ignorados na comparação: `00123` e `123` são a mesma chapa.
- Se o `funcionarios.csv` vier sem alguma coluna, o app avisa e continua com a
  base anterior.

> [!WARNING]
> O `config.ini` guarda a senha do banco. Ele está no `.gitignore` e nunca deve
> ir para o GitHub.

---

## Estrutura do projeto

```
index.html                          # o app inteiro: interface, regras, armazenamento e exportação
automacao/
├── Atualizar funcionarios.bat      # duplo clique para atualizar a base
├── atualizar_funcionarios.py       # consulta o banco e grava funcionarios.csv
├── funcionarios.sql                # consulta da base (editar com as tabelas do sistema)
└── config.exemplo.ini              # modelo do config.ini (conexão e pasta de dados)
docs/images/                        # logo e imagens deste README
```

Dentro do `index.html`:

```
<style>             # tokens de cor, grade compacta, animações
<script>
├── base de funcionários (funcionarios.csv; fictícia no modo demonstração)
├── colunas e regras de cada campo
├── autocompletar estilo Excel
├── lançamento, edição inline e duplicatas
├── grade, filtros estilo Excel e atrasadas por filial
├── exclusão com desfazer, Cobrei hoje e Copiar tabela
├── notificações
└── armazenamento: pasta, advertencias.json, backup/, exportacoes/
```
