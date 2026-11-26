---
title: "3 pilares - Fury"
subject: "Gerência de Configuração"
company: "Mercado Livre"
platform: "Fury"
type: "Anotações de estudo"
tags:
  - fury
  - gerencia-de-configuracao
  - engenharia-de-plataforma
  - devex
  - cicd
references:
  - "Javi Cardoso (2024)"
  - "Juliano Marcos Martins (2024)"
  - "Juan José Orjuela (2025)"
---

# 3 pilares - Fury

## Contexto - Unified Developer Experience (DevEx)

A Fury é a plataforma interna de desenvolvimento (Internal Developer Platform, IDP) do Mercado Livre. A ideia da plataforma é fazer com que equipes diferentes consigam trabalhar de uma forma semelhante, sem necessariamente terem que utilizar as mesmas tecnologias.

Segundo o artigo de Javi Cardoso, em abril de 2024 a empresa tinha mais de 26 mil microsserviços, 15 mil pessoas na área de tecnologia, 25 mil pull requests abertas por semana e 19 mil deploys por dia. A Fury suportava 10 tipos de aplicação e 11 linguagens de programação.

O problema não é somente a quantidade de aplicações, mas a quantidade de combinações possíveis entre linguagens, frameworks, arquiteturas, ferramentas e metodologias. Se cada equipe tivesse que desenvolver seus próprios mecanismos de segurança, build e deploy, haveria uma complexidade muito grande para gerenciar tudo isso.

A questão da Unified Developer Experience é justamente abstrair parte dessa complexidade e disponibilizar uma experiência de desenvolvimento unificada. Para isso, o artigo apresenta três pilares:

1. Source Code Authentication / Authorization (AuthN/AuthZ);
2. Common Tooling;
3. Standard Pipelines.

**Artigo-base:** Javi Cardoso (2024), *Safe but flexible: the DevEx-based code management culture at Mercado Libre*.

---

## 1. Source Code Authentication / Authorization - Acesso ao código-fonte

O primeiro pilar está relacionado à questão de quem consegue acessar o código-fonte e o que essa pessoa consegue fazer dentro dos repositórios. Imagine uma organização com milhares de desenvolvedores e repositórios. Não faz sentido que todos tenham acesso irrestrito a tudo, porém também não faz sentido impedir a colaboração entre equipes.

### 1.1. Authentication (AuthN) - Autenticação

A autenticação está relacionada à identificação de quem está tentando acessar determinado recurso. Antes de definir o que o desenvolvedor consegue fazer, é necessário saber quem ele é.

O Mercado Livre utiliza recursos do próprio GitHub para auxiliar no controle de acesso, entre eles:

- **Internet Protocol Allowlist (IP Allowlist):** restringe o acesso a partir de endereços IP autorizados. Não substitui a autenticação do usuário, mas acrescenta uma restrição de segurança relacionada à origem da conexão.
- **Enterprise Managed Users (EMU):** permite que a organização gerencie o ciclo de vida das contas dos desenvolvedores, desde a criação e concessão de acesso até a remoção do usuário da empresa.

Exemplo: quando um desenvolvedor deixa a empresa, não se deve depender dele para remover seus acessos. O gerenciamento centralizado permite que a organização faça a revogação de acordo com suas políticas.

### 1.2. Authorization (AuthZ) - Autorização por equipes

A autorização vem depois da identificação do usuário. Está relacionada aos recursos que ele pode acessar e às ações que ele tem permissão para realizar.

O Mercado Livre utiliza GitHub Teams para representar a estrutura organizacional da empresa e associar permissões aos grupos de desenvolvedores.

Um exemplo apresentado no artigo é uma equipe com 100 desenvolvedores que possui acesso aos seus 200 repositórios. Não é necessário liberar todos os demais repositórios para que essa equipe consiga realizar seu trabalho.

Além das equipes responsáveis pelas aplicações, existem equipes especializadas em determinadas tecnologias. Elas podem orientar outras equipes sobre atualização de bibliotecas, utilização de ferramentas e boas práticas.

Propriedades:

- Controle de acesso de acordo com as responsabilidades;
- Gerenciamento de permissões por equipes;
- Redução do risco de acesso indevido;
- Possibilidade de colaboração sem precisar liberar permissões irrestritas.

### 1.3. Visibilidade dos repositórios

O artigo apresenta quatro níveis de visibilidade e acesso:

| Nível | Funcionamento |
| --- | --- |
| Public | Repositórios públicos, utilizados também para contribuições open source. |
| Internal | Repositórios acessíveis internamente na empresa, favorecendo a colaboração. |
| Private | Repositórios restritos às equipes responsáveis. |
| Locked | Repositórios mais sensíveis, restritos a desenvolvedores especificamente autorizados. |

Locked é a classificação descrita pelo Mercado Livre, não necessariamente um tipo de visibilidade nativo do GitHub.

### 1.4. InnerSource

O InnerSource seria a aplicação de ideias do open source dentro da própria empresa. Ao invés de cada equipe ficar isolada, é possível compartilhar conhecimento, ferramentas e soluções internamente, respeitando as permissões de cada repositório.

Por exemplo, uma equipe especializada em Java pode orientar outras equipes sobre uma biblioteca que precisa ser atualizada. Não precisa ser a equipe responsável pelo desenvolvimento de todos os projetos Java da empresa.

### 1.5. Problemas que o primeiro pilar resolve

- Falta de controle sobre quem acessa o código;
- Dificuldade para gerenciar usuários em uma organização grande;
- Excesso de permissões;
- Isolamento entre equipes;
- Dificuldade para compartilhar soluções e boas práticas.

**Referência:** Cardoso (2024), seções *Source code AuthN/AuthZ*, *AuthZ based on teams* e *AuthZ based on visibility and pushing inner sourcing*.

---

## 2. Common Tooling - Ferramentas comuns

A ideia do segundo pilar é disponibilizar ferramentas comuns para os desenvolvedores. Ao invés de cada equipe ter que criar toda a sua estrutura de trabalho, a plataforma disponibiliza serviços que auxiliam no processo de desenvolvimento.

O ciclo apresentado no artigo é commit, build, test e deploy. A questão é fazer com que esse processo seja familiar para o desenvolvedor, independente da tecnologia da aplicação.

Os serviços são integrados à plataforma e podem ser acessados por interface web, linha de comando e interface de programação de aplicações (Application Programming Interface, API).

### 2.1. Fury Command Line Interface (Fury CLI)

Interface de linha de comando que facilita a interação do desenvolvedor com a Fury e a configuração do ambiente local.

Propriedades e utilidades:

- Configuração do ambiente de desenvolvimento;
- Interação com as aplicações e repositórios;
- Execução de tarefas do dia a dia pelo terminal;
- Redução da necessidade de utilizar várias ferramentas separadas.

Martins (2024) explica que a interface permite baixar a aplicação, executá-la localmente, testá-la e criar versões para implantação.

**Referências:** Cardoso (2024), *Common tooling*; Martins (2024), *Building apps has never been this easy at Mercado Libre*.

### 2.2. Artifact Repositories - Repositórios de artefatos

São utilizados para publicar e recuperar as dependências das aplicações. A ideia é facilitar o compartilhamento e o gerenciamento de componentes que podem ser utilizados por diferentes projetos.

Exemplo: uma equipe desenvolve uma biblioteca de funcionalidades comuns. Ao invés de copiar o código dessa biblioteca para todos os projetos, pode disponibilizá-la como uma dependência versionada.

Propriedades e benefícios:

- Reutilização de bibliotecas;
- Distribuição de dependências;
- Organização das versões dos componentes;
- Menor duplicação de código entre aplicações.

Uma diferença importante: um repositório de dependências não é necessariamente o mesmo registry em que são armazenadas as imagens Docker finais das aplicações.

**Referência:** Cardoso (2024), *Common tooling*.

### 2.3. Official Software Development Kits (Official SDKs)

São kits de desenvolvimento oficiais utilizados para facilitar a integração com os serviços disponibilizados pela Fury.

Ao invés de cada equipe implementar do zero a comunicação com um serviço da plataforma, pode utilizar um componente oficial que já disponibiliza as funcionalidades necessárias para essa integração.

Propriedades e benefícios:

- Reutilização de componentes;
- Padronização das integrações;
- Redução do esforço de desenvolvimento;
- Facilidade para orientar atualizações e boas práticas.

O artigo não informa todas as bibliotecas ou os protocolos que compõem esses kits.

**Referência:** Cardoso (2024), *Common tooling*.

### 2.4. Release Process

É o sistema proprietário de integração contínua e entrega contínua (Continuous Integration / Continuous Delivery, CI/CD) do Mercado Livre. Sua responsabilidade é gerenciar o pipeline e auxiliar na criação de novas versões das aplicações.

O problema que ele resolve é a questão de como controlar e validar as mudanças realizadas por milhares de desenvolvedores sem depender de processos manuais e diferentes para cada equipe.

#### Integração contínua e entrega contínua

- **Continuous Integration:** integrar alterações com frequência e verificar automaticamente se o código continua funcionando.
- **Continuous Delivery:** manter o software em condições de ser entregue, automatizando as etapas necessárias para preparar uma versão.
- **Continuous Deployment:** é uma prática diferente, na qual alterações aprovadas também são implantadas automaticamente em produção. Não significa que todo merge na Fury necessariamente gere um deploy em produção.

#### Validações automatizadas

O Release Process foi introduzido em 2018 e utiliza ferramentas open source. Martins (2024) informa que ele realiza sete validações adaptadas às necessidades da empresa, mas cita apenas cinco:

1. Dependências - verificar os componentes utilizados;
2. Branching models - verificar a conformidade com as regras de ramificação;
3. Continuous Integration - verificar a integração;
4. Code Coverage - avaliar a cobertura de código pelos testes;
5. Hard-coded Credentials - identificar credenciais inseridas diretamente no código.

Se uma validação falhar, o fluxo é bloqueado até que o problema seja corrigido.

A análise da qualidade do código e a avaliação de vulnerabilidades aparecem no artigo de Cardoso, porém não temos confirmação de que sejam exatamente as duas validações restantes dessa lista de sete.

#### Como funciona o processo?

De forma conceitual, podemos pensar no seguinte fluxo:

```text
Alteração no Git / Pull Request
            |
            v
       Release Process
            |
       Validações do pipeline
          /       \
       Falha      Sucesso
         |           |
       Corrigir    Fluxo pode prosseguir
```

O pipeline pode envolver testes, análises, construção e preparação de versões. Não é necessário que todas essas tarefas sejam implementadas em um único serviço.

O Release Process não é uma imagem Docker. Ele é o sistema que gerencia o fluxo. Uma imagem Docker pode ser utilizada como ambiente para executar uma etapa do pipeline, porém isso é diferente da responsabilidade de coordenar essa etapa.

#### Propriedades e problemas que resolve

- Automação do processo de integração;
- Controle de mudanças e validação de alterações;
- Padronização das verificações;
- Redução de erros e de tarefas manuais;
- Controle da criação de versões;
- Aplicação de boas práticas e segurança durante o desenvolvimento.

A questão principal é que as equipes não precisam reinventar toda a lógica de integração e entrega a cada novo projeto.

**Referências:** Cardoso (2024), *Common tooling*; Juliano Marcos Martins (2024), *Efficient code integration with Release Process*, em *The technological evolution at Mercado Libre: from the monolith to the multicloud platform*.

### 2.5. Building System

O Building System é responsável pela construção e armazenamento dos pacotes das aplicações. A ideia é abstrair a complexidade do build e do empacotamento de aplicações desenvolvidas em diferentes linguagens, mantendo um processo padronizado.

O problema não é somente compilar o código. Cada linguagem possui suas próprias ferramentas de construção, dependências, versões de compiladores e ambientes de execução. A plataforma precisa lidar com essas diferenças sem fazer com que todas as equipes tenham que utilizar uma mesma linguagem.

#### Como a construção multilinguagem pode funcionar?

Quando uma aplicação é criada, o Fury prepara o repositório, as permissões, o pipeline e uma estrutura inicial com imagem de container pré-configurada, de acordo com a tecnologia escolhida (Martins, 2024).

O fluxo abaixo é um exemplo de como podemos entender a construção por dentro, não uma descrição da arquitetura interna confirmada do Fury:

1. Identificar a tecnologia e obter uma revisão específica do código-fonte;
2. Preparar o ambiente de construção com as ferramentas necessárias;
3. Resolver as dependências e realizar a construção, os testes e as verificações do pipeline;
4. Empacotar a aplicação em uma imagem Docker, quando esse for o formato de entrega;
5. Identificar a versão e publicar o artefato em um registry interno;
6. Disponibilizar o artefato para o Deployment Service.

Os passos 1 a 6 representam as responsabilidades de um fluxo de build e entrega, não uma ordem obrigatória de execução de todos os testes.

Orjuela (2025) documenta testes unitários, compatibilidade de dependências, busca de vulnerabilidades, análise estática e produção do artefato. O resultado normalmente é uma imagem Docker armazenada internamente.

#### Exemplo de construção em diferentes linguagens

| Linguagem | Ferramenta de exemplo | Resultado intermediário |
| --- | --- | --- |
| Java | Gradle ou Maven, com Java Development Kit | Arquivo Java Archive (JAR) |
| Go | Compilador Go | Executável |
| Python | Ferramentas de empacotamento e gerenciamento de dependências | Pacote ou código com dependências |
| JavaScript | Node Package Manager e ferramentas do projeto | Código ou bundle |

Essas ferramentas são exemplos para entender o processo. Os artigos não confirmam que o Building System utilize exatamente esses mecanismos para cada linguagem.

#### Docker - Imagem-base e imagem final

O Docker não elimina a necessidade de compilar uma linguagem. Ele permite empacotar o resultado da construção junto com os componentes necessários para a aplicação ser executada.

Uma forma de resolver a questão da padronização é utilizar imagens-base. Por exemplo, uma imagem com Java Development Kit (JDK) e Gradle pode ser reutilizada como ambiente de construção de projetos Java. Para Go seria necessário outro ambiente.

A imagem-base não é a imagem final de todos os projetos. A imagem final é criada com o conteúdo daquela versão específica da aplicação.

```text
Ambiente de build Java + código Java -> arquivo JAR -> imagem da aplicação Java
Ambiente de build Go   + código Go   -> executável -> imagem da aplicação Go
                                                        |
                                                        v
                                            Formato comum de distribuição
```

Uma alternativa técnica é o Docker Multi-stage Build (construção em múltiplos estágios). Em um primeiro estágio são utilizadas as ferramentas de build; em outro, são incluídos somente os arquivos e componentes necessários para executar o software. Por exemplo, o Java Runtime Environment (JRE) pode executar um JAR sem precisar levar todas as ferramentas de desenvolvimento para produção.

Essa questão das imagens-base e da construção em múltiplos estágios é um exemplo técnico de implementação. As fontes consultadas não detalham se a Fury utiliza exatamente esse modelo de forma interna.

#### Versionamento, imutabilidade e armazenamento

Uma imagem gerada pode ser identificada pela versão e pelo digest, que é um identificador criptográfico do conteúdo da imagem. Uma tag, por si só, pode ser alterada, enquanto o digest identifica aquele conteúdo específico.

Segundo Orjuela (2025), o conteúdo de uma versão criada na Fury permanece imutável. É possível implantá-la em diferentes scopes e com configurações diferentes sem reconstruir o artefato.

É a ideia de *Build Once, Deploy Many*: construir uma vez e implantar várias vezes.

Exemplo: a versão 1.2.0 de um serviço é construída e disponibilizada para testes. Após a aprovação, utiliza-se exatamente o mesmo artefato em produção. Se o código mudar, cria-se outra versão. Isso reduz diferenças introduzidas por uma nova construção.

O registry funciona como o local de armazenamento e distribuição das imagens. O Deployment Service pode recuperar a versão necessária, sem ter que repetir o processo de compilação.

#### Complexidade interna

Em um sistema dessa dimensão existem outras questões que precisam ser consideradas, como execução paralela, filas de tarefas, cache, isolamento de ambientes, controle de falhas e gerenciamento das versões das ferramentas de build. São desafios gerais de engenharia de um sistema multilinguagem, e não detalhes da implementação da Fury divulgados pelos artigos.

#### Propriedades e problemas que resolve

- Heterogeneidade das tecnologias;
- Falta de padronização dos processos de construção;
- Empacotamento e distribuição inconsistentes;
- Repetição manual das configurações de build;
- Rastreabilidade e gerenciamento de artefatos;
- Reutilização de versões entre ambientes;
- Redução de problemas causados por reconstruções diferentes.

A questão principal é que **o Building System padroniza o processo de construção, enquanto o Docker padroniza o formato de distribuição das aplicações que utilizam containers**.

**Referências:** Cardoso (2024), *Common tooling*; Martins (2024), *Building apps has never been this easy at Mercado Libre*; Juan José Orjuela (2025), *Version creation ≠ Deployment* e *Version creation (Build)*, em *30.000 deployments per day? Here’s how we operate without losing our minds*.

### 2.6. Compute Service

Está relacionado à otimização dos recursos computacionais, buscando um equilíbrio entre o custo e o desempenho das aplicações.

Imagine um serviço que utiliza mais memória ou processamento do que realmente precisa. Isso gera custo desnecessário. Também existe o problema contrário, quando a aplicação não possui recursos suficientes para atender suas requisições.

Propriedades e questões relacionadas:

- Uso eficiente de processamento e memória;
- Capacidade de atender à demanda das aplicações;
- Desempenho e otimização de custos;
- Abstração da complexidade dos recursos de infraestrutura.

O artigo de Orjuela também cita reimplantações automáticas com ajustes de recursos, porém não detalha a arquitetura interna do Compute Service.

**Referências:** Cardoso (2024), *Common tooling*; Orjuela (2025), *Automation: the invisible muscle*.

### 2.7. Deployment Service

Responsável pela orquestração das diferentes estratégias de implantação. Ao invés de construir novamente o código, utiliza o artefato já disponibilizado para executar determinada versão da aplicação no ambiente desejado.

#### Scopes

Um scope é uma unidade de execução de uma aplicação, formada por instâncias e suas configurações. Uma aplicação pode possuir vários scopes, inclusive vários de produção, para finalidades ou segmentos de tráfego diferentes.

Por exemplo, um scope pode ser utilizado para testar alterações, enquanto outro atende aos usuários. Dessa forma, não precisamos tratar toda a aplicação como um único ambiente de implantação.

#### Estratégias de implantação

A estratégia é escolhida considerando a criticidade do serviço e o risco aceitável (Orjuela, 2025).

| Estratégia | Funcionamento conceitual | Característica |
| --- | --- | --- |
| Blue-Green | Mantém dois ambientes e direciona o tráfego à nova versão após sua validação. | Facilita um retorno rápido, porém exige recursos adicionais. |
| Canary (Canary-Safe no contexto do Fury) | Expõe inicialmente a nova versão a uma parte do tráfego. | Permite analisar o comportamento em produção antes de ampliar a exposição. |
| Rolling Update | Substitui as instâncias antigas progressivamente. | Evita duplicar toda a infraestrutura, mas exige cuidado com a coexistência de versões. |
| Initial | Realiza a implantação inicial de um novo scope. | Estabelece uma versão de referência funcional para o ambiente. |
| All-In | Estratégia citada entre as opções da plataforma. | O artigo não descreve seu funcionamento detalhado. |

##### Blue-Green Deployment

É uma das estratégias mais interessantes para explicar na apresentação.

```text
Antes da atualização:
Usuários -> Blue (versão 1.0, ativa)
            Green (versão 2.0, em preparação)

Depois da validação:
            Blue (versão 1.0, anterior)
Usuários -> Green (versão 2.0, ativa)
```

Se a nova versão apresentar um problema, o tráfego pode retornar para o ambiente anterior, desde que ele permaneça disponível e compatível. Isso é o rollback. A estratégia reduz o risco de indisponibilidade, mas não resolve automaticamente alterações incompatíveis de banco de dados, por exemplo.

Martins (2024) descreve uma troca gradual de tráfego no Blue-Green; Orjuela (2025) apresenta a troca após validação. A ideia comum é preparar a nova versão sem afetar imediatamente a versão ativa. O artigo de Cardoso ainda menciona a preparação para Blue-Green facilitada por dois cliques no Release Process, não que toda a implantação obrigatoriamente ocorra em dois cliques.

#### Propriedades e problemas que resolve

- Complexidade de disponibilizar novas versões;
- Gerenciamento de ambientes e de tráfego;
- Risco de indisponibilidade durante atualizações;
- Dificuldade de rollback;
- Reutilização de artefatos sem novo build;
- Possibilidade de adequar a implantação à criticidade do serviço.

O Deployment Service não precisa saber como o Java, Go ou Python foram construídos. Quando recebe uma imagem compatível com a infraestrutura, sua responsabilidade está na implantação e na execução daquela versão.

**Referências:** Cardoso (2024), *Common tooling*; Martins (2024), *Simplifying application deployment with Scopes* e *Deploying with different strategies according to scenario criticality*; Juan José Orjuela (2025), *Supported deployment strategies*, *The ecosystem behind the number* e *Deploy (Orchestration)*.

### 2.8. Logging Service

Responsável pela centralização dos logs das aplicações. Os logs são registros de eventos que ocorrem durante a execução do software, como erros e informações sobre determinadas operações.

Ao invés de procurar informações separadamente em cada instância, a centralização facilita a análise do comportamento das aplicações.

Propriedades e benefícios:

- Centralização de registros;
- Identificação de falhas;
- Auxílio no diagnóstico de problemas;
- Acompanhamento das aplicações em execução.

Logs não são a mesma coisa que métricas. Um log descreve um evento; uma métrica representa um valor medido, como a taxa de erros em determinado período. Os dois podem auxiliar no monitoramento.

**Referências:** Cardoso (2024), *Common tooling*; Martins (2024), *Empowering developers with app monitoring tools*.

### 2.9. Shift Left

Não é um dos oito serviços do Common Tooling. É uma prática de antecipar as verificações de qualidade e segurança para etapas anteriores do desenvolvimento.

Ao invés de descobrir que uma aplicação possui problemas somente quando ela chega em produção, a ideia é identificar esses problemas ainda na escrita ou integração do código.

Um exemplo apresentado no artigo é a utilização de pre-commit hooks, que são verificações realizadas antes da criação de um commit. Elas podem auxiliar a identificar informações sensíveis e outros problemas antes do envio do código ao repositório. Hooks locais não substituem as validações centralizadas do pipeline.

Propriedades:

- Identificação antecipada de problemas;
- Feedback mais rápido para o desenvolvedor;
- Redução do retrabalho;
- Prevenção de falhas antes da implantação.

**Referência:** Cardoso (2024), *Common tooling*.

### 2.10. Relação entre os três serviços principais

Para entender a diferença entre Release Process, Building System e Deployment Service, basta pensar nas responsabilidades de cada um.

| Serviço | Responsabilidade |
| --- | --- |
| Release Process | Gerenciar e coordenar o pipeline de integração e entrega. |
| Building System | Construir, empacotar e armazenar o artefato da aplicação. |
| Deployment Service | Orquestrar a implantação do artefato nos ambientes. |

```text
Release Process - gerencia o pipeline
    |
    +-- Validações e critérios de qualidade
    +-- Building System - constrói e armazena a versão
    +-- Deployment Service - implanta a versão quando solicitado
```

A representação acima é conceitual. Não é um diagrama oficial de dependências ou da comunicação interna entre os serviços da Fury.

---

## 3. Standard Pipelines - Pipelines padronizados

A questão do terceiro pilar é como manter critérios comuns de qualidade, segurança e boas práticas, mesmo permitindo que as equipes utilizem tecnologias e modelos de trabalho diferentes.

O Common Tooling disponibiliza ferramentas para os desenvolvedores. O Standard Pipelines está mais relacionado àquilo que precisa ser garantido durante o desenvolvimento, independente das ferramentas utilizadas.

### 3.1. Stable Branch - Branch estável

Uma das questões levantadas no artigo é que cada equipe pode escolher seu próprio modelo de ramificação (branching model). Porém, deve existir uma branch que represente o código estável e pronto para produção.

Dois exemplos de modelos de ramificação:

- **Gitflow:** organiza o desenvolvimento utilizando diferentes branches, normalmente uma principal, uma de desenvolvimento e outras para funcionalidades, releases e correções urgentes.
- **Trunk-Based Development:** prioriza integrações frequentes em uma branch principal, utilizando mudanças menores e branches de vida curta quando necessário.

A Stable Branch não é necessariamente o nome de uma branch. É uma função dentro do processo de desenvolvimento: representar uma versão estável do código.

As feature branches são utilizadas para desenvolver e refinar alterações antes de integrá-las ao código estável. A forma exata dessa integração varia conforme o modelo de ramificação utilizado.

Propriedades:

- Liberdade de escolha do branching model;
- Manutenção de uma referência de código estável;
- Controle da integração de novas funcionalidades;
- Redução de mudanças que comprometem a estabilidade.

Um código pronto para produção não significa necessariamente que ele já esteja implantado em produção. A criação da versão e a implantação são processos distintos.

**Referência:** Cardoso (2024), *Standard pipelines*.

### 3.2. Critérios de qualidade, segurança e boas práticas - Building Blocks

O artigo estabelece cinco critérios para a manutenção da estabilidade do código. A questão é fazer com que eles sejam respeitados independente da linguagem utilizada.

1. **Code Coverage - cobertura de código:** manter uma cobertura elevada de código pelos testes. Isso não garante por si só que todos os comportamentos importantes foram testados.
2. **Testes funcionando corretamente:** verificar se os testes executam de forma adequada e não apresentam falhas que comprometam a confiança na aplicação.
3. **Bibliotecas seguras e estáveis:** evitar dependências conhecidamente vulneráveis ou inadequadas para o projeto.
4. **Hard-coded Secrets:** evitar senhas, tokens e outras credenciais inseridas diretamente no código-fonte.
5. **Code Smells e más práticas:** reduzir problemas relacionados à qualidade e manutenção do código, como duplicações excessivas e funções desnecessariamente complexas.

O artigo não define um percentual de cobertura obrigatório para todas as aplicações, nem afirma que todos os projetos possuem exatamente a mesma configuração de validação.

#### O que são os Building Blocks?

São componentes reutilizáveis desenvolvidos para auxiliar as equipes a manter os padrões de qualidade durante o ciclo de vida do software (Software Development Life Cycle, SDLC).

Ao invés de cada equipe criar todo o seu processo de verificação do zero, a empresa disponibiliza capacidades que podem ser utilizadas em diferentes pipelines.

Os quatro grupos de verificações mencionados no artigo são:

| Building Block / área | Responsabilidade |
| --- | --- |
| Code Coverage | Avaliação da cobertura de código pelos testes. |
| Code Quality | Verificações relacionadas à qualidade do código e às boas práticas. |
| Dependencies | Avaliação e gerenciamento de dependências. |
| Vulnerability Assessment | Avaliação de vulnerabilidades de segurança. |

Os cinco critérios e as quatro áreas não precisam ter uma correspondência de um para um. Uma biblioteca segura, por exemplo, está relacionada tanto à avaliação de dependências quanto à avaliação de vulnerabilidades. O artigo não especifica em qual componente ficam as verificações de credenciais nem o funcionamento interno de cada bloco.

#### Quality Gates

É um conceito que podemos utilizar para entender como os critérios se relacionam com o pipeline: são condições que precisam ser satisfeitas para que uma mudança possa avançar.

Exemplo: supondo que um projeto possua uma exigência de 80% de cobertura de código, uma mudança que reduza essa cobertura abaixo do limite pode ser bloqueada. Os 80% são apenas um exemplo, não um valor documentado pelo Mercado Livre.

A questão dos Quality Gates é definir as condições; a dos Building Blocks é fornecer capacidades para realizar as verificações. O Release Process gerencia a execução do fluxo. Não são três nomes para a mesma coisa.

**Referências:** Cardoso (2024), *Standard pipelines*; Martins (2024), *Efficient code integration with Release Process*; Orjuela (2025), *Version creation (Build)*, como exemplos complementares de verificações automatizadas.

### 3.3. Virtual Supply Chain

O artigo utiliza o termo Virtual Supply Chain para a consolidação das capacidades de qualidade utilizadas durante o ciclo de desenvolvimento. A ideia é que as diferentes equipes consigam utilizar mecanismos comuns ao invés de desenvolver tudo individualmente.

Não é necessariamente um serviço separado do Fury. O artigo não fornece uma arquitetura detalhada dessa cadeia.

A partir disso, uma equipe que trabalha com Java e outra que trabalha com Go podem utilizar mecanismos específicos de cada linguagem, mantendo objetivos semelhantes de cobertura, qualidade e segurança.

```text
Equipes e tecnologias diferentes
                |
                v
       Pipelines padronizados
                |
       Capacidades reutilizáveis
  Cobertura | Qualidade | Dependências | Vulnerabilidades
                |
                v
       Código com critérios comuns
```

### 3.4. Flexibilidade e feedback contínuo

Outro ponto importante é que padronizar o pipeline não significa que todas as aplicações precisam trabalhar exatamente da mesma maneira. A empresa também considera a flexibilidade de configuração e o feedback dos desenvolvedores para melhorar as verificações ao longo do tempo.

Por exemplo, o mecanismo utilizado para medir cobertura em Java não precisa ser o mesmo utilizado em Go. O que deve ser mantido é o objetivo da verificação, respeitando os critérios e configurações aplicáveis ao projeto.

#### Problemas que o terceiro pilar resolve

- Falta de critérios comuns entre as equipes;
- Diversidade de ferramentas e modelos de ramificação;
- Dificuldade de manter o código estável;
- Utilização de dependências inseguras;
- Falhas de qualidade e exposição de informações sensíveis;
- Repetição da implementação dos mecanismos de validação.

A ideia principal é **padronizar os critérios, sem retirar a flexibilidade das equipes**.

**Referência:** Cardoso (2024), *Standard pipelines* e *Conclusions*.

---

## 4. Relação dos três pilares com Gerência de Configuração

| Conceito | Relação com a Fury |
| --- | --- |
| Identificação dos itens de configuração | Código, dependências, artefatos e configurações das aplicações. |
| Controle de acesso | Autenticação, autorização e permissões por equipes. |
| Controle de versão | Histórico do código e identificação das versões construídas. |
| Controle de mudanças | Branches, pull requests e validações automatizadas. |
| Baseline (linha de base) | Versão de referência formalmente aprovada; uma Stable Branch pode auxiliar na sua formação, mas não é automaticamente uma baseline formal. |
| Gestão de releases | Preparação, construção e armazenamento das versões. |
| Gestão de ambientes | Scopes e configurações de implantação. |
| Auditoria e rastreabilidade | Possibilidade de associar mudanças, versões e artefatos identificados. |
| Garantia da qualidade | Critérios, verificações reutilizáveis e controle do avanço das mudanças. |

Essa relação é uma interpretação dos conceitos de Gerência de Configuração aplicados ao caso. Não significa que os artigos documentem uma implementação formal de todas as atividades da disciplina.

A questão dos três pilares pode ser resumida da seguinte forma: o primeiro controla o acesso ao código, o segundo disponibiliza ferramentas para trabalhar com ele e o terceiro mantém os padrões que devem ser respeitados durante esse processo.

---

## 5. Referências - artigos utilizados

### Artigo-base dos três pilares

**CARDOSO, Javi.** *Safe but flexible: the DevEx-based code management culture at Mercado Libre*. Tecnología de Mercado Libre, Medium, 11 de abril de 2024.

- Fundamenta os três pilares da Unified Developer Experience;
- Source Code Authentication / Authorization, Common Tooling e Standard Pipelines;
- Stable Branch, critérios de qualidade, Building Blocks e Virtual Supply Chain.

[Artigo original](https://medium.com/mercadolibre-tech/safe-but-flexible-the-devex-based-code-management-culture-at-mercado-libre-9b1dfde6f1b6)

### Artigo complementar - Release Process e criação de aplicações

**MARTINS, Juliano Marcos.** *The technological evolution at Mercado Libre: from the monolith to the multicloud platform*. Tecnología de Mercado Libre, Medium, 22 de fevereiro de 2024.

- Building apps has never been this easy at Mercado Libre;
- Simplifying application deployment with Scopes;
- Efficient code integration with Release Process;
- Deploying with different strategies according to scenario criticality;
- Empowering developers with app monitoring tools.

[Artigo original](https://medium.com/mercadolibre-tech/the-technological-evolution-at-mercado-libre-fb269776a4e8)

### Artigo complementar - Building System e Deployment Service

**ORJUELA, Juan José.** *30.000 deployments per day? Here’s how we operate without losing our minds*. Tecnología de Mercado Libre, Medium, 21 de outubro de 2025.

- Supported deployment strategies;
- The ecosystem behind the number;
- Version creation ≠ Deployment;
- Version creation (Build);
- Deploy (Orchestration);
- Automation: the invisible muscle.

[Artigo original](https://medium.com/mercadolibre-tech/30-000-deployments-per-day-heres-how-we-operate-without-losing-our-minds-0eddc0480fb9)

Os três artigos se complementam: Cardoso apresenta os pilares, Martins detalha a criação de aplicações e a integração de código, e Orjuela aprofunda a construção das versões e as implantações. Os exemplos de ferramentas, comandos e arquiteturas internas utilizados nas anotações servem para entender os conceitos, não para afirmar detalhes proprietários que não foram publicados.
