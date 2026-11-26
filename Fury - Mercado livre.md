# Fury - Mercado livre

## 1. Engenharia de plataforma

A ideia da engenharia de plataforma é simplificar o trabalho dos desenvolvedores. Ao invés de cada equipe ter que configurar toda a infraestrutura, criar suas ferramentas e definir seus próprios processos de implantação, existe uma equipe responsável por disponibilizar essas coisas de forma centralizada.

O desenvolvedor consegue focar mais naquilo que realmente precisa fazer, que é o desenvolvimento do produto.

### IDP (Internal Developer Platform)

É uma plataforma interna de desenvolvimento que disponibiliza ferramentas e serviços para as equipes de forma self-service.

- Criação de projetos e repositórios;
- CI/CD;
- Infraestrutura;
- Segurança e monitoramento;
- Golden Paths (caminhos já definidos para realizar determinadas tarefas).

A Fury é a IDP do Mercado Livre.

## 2. Contexto histórico

Inicialmente, o Mercado Livre trabalhava com uma arquitetura monolítica em Java. As funcionalidades estavam concentradas em uma mesma aplicação e as alterações realizadas pelas equipes acabavam tendo impacto umas sobre as outras.

Com o crescimento da empresa, começaram a surgir alguns problemas:

- Dificuldade para manter e evoluir o código;
- Conflitos entre funcionalidades;
- Demora para disponibilizar novas versões;
- Dificuldade para testar e corrigir problemas.

Por volta de 2010, a empresa começou a migrar para uma arquitetura de microsserviços, passando pela plataforma MeliCloud. A ideia era fazer com que os serviços pudessem ser desenvolvidos e implantados de forma independente.

Isso resolveu parte dos problemas do monólito, porém trouxe outros. Cada equipe passou a ter mais liberdade sobre suas tecnologias e infraestrutura, fazendo com que os processos ficassem cada vez mais heterogêneos. A questão deixou de ser somente como desenvolver o software e passou a ser também como gerenciar milhares de aplicações diferentes.

## 3. Surgimento da Fury

A Fury surgiu em 2015 para resolver essa questão de complexidade, centralizando ferramentas, infraestrutura e processos de desenvolvimento.

Seus principais objetivos são:

- Reduzir custos;
- Melhorar a governança e a segurança;
- Padronizar os processos;
- Reduzir a carga cognitiva dos desenvolvedores;
- Manter a liberdade de escolha das equipes.

A plataforma funciona como uma camada de abstração entre os desenvolvedores e a infraestrutura. O acesso pode ser feito por interface web, CLI e API.

### Como funciona na prática?

O desenvolvedor escolhe o tipo de aplicação e a tecnologia que deseja utilizar. A Fury auxilia na criação do repositório, nas permissões, na configuração do pipeline e na estrutura inicial do projeto.

O processo de desenvolvimento pode ser resumido em commit, build, test e deploy. Isso não significa que todas as equipes precisam utilizar a mesma linguagem ou trabalhar exatamente da mesma forma.

## 4. Os três pilares da Unified DevEx

DevEx (Developer Experience) é a experiência do desenvolvedor com as ferramentas, tecnologias e processos utilizados no dia a dia.

Segundo Javi Cardoso (2024), o desafio da Fury é unificar essa experiência mesmo com 10 tipos de aplicações e 11 linguagens de programação suportadas. Para isso, o artigo apresenta três pilares.

### Pilar 1 - Source Code AuthN/AuthZ

Responsável pela questão de acesso ao código-fonte.

- **AuthN (Authentication):** identifica quem está tentando acessar o código.
- **AuthZ (Authorization):** define quais recursos essa pessoa pode acessar e quais ações pode realizar.
- **IP Allowlist:** restringe o acesso ao GitHub a partir de endereços IP autorizados.
- **Enterprise Managed Users (EMU):** gerenciamento do ciclo de vida dos usuários da organização no GitHub.
- **GitHub Teams:** organização das permissões de acordo com as equipes e suas responsabilidades.

#### Visibilidade dos repositórios

- Public: código disponível publicamente;
- Internal: permite a colaboração entre pessoas da empresa;
- Private: acesso restrito às equipes responsáveis;
- Locked: repositórios sensíveis, com acesso ainda mais restrito.

A empresa também incentiva o InnerSource, que seria a colaboração entre equipes dentro da própria organização, seguindo práticas semelhantes às de projetos open source.

### Pilar 2 - Common Tooling

A ideia desse pilar é disponibilizar ferramentas comuns para as equipes, reduzindo a necessidade de cada uma ter que criar seus próprios processos.

#### Fury CLI

Interface de linha de comando utilizada para realizar tarefas do dia a dia, como configurar o ambiente local e interagir com as aplicações da plataforma.

#### Artifact Repositories

Repositórios utilizados para publicar e recuperar dependências das aplicações. Facilitam o compartilhamento de bibliotecas entre projetos.

#### Official SDKs

SDKs oficiais que facilitam a integração das aplicações com os serviços disponibilizados pela Fury. Ao invés de cada equipe desenvolver sua própria integração, ela pode utilizar os componentes já disponibilizados.

#### Release Process

É o sistema proprietário de CI/CD do Mercado Livre, responsável por gerenciar o pipeline de desenvolvimento e auxiliar na criação de novas versões.

Desde 2018, o processo utiliza ferramentas open source e conta com sete validações automatizadas. O artigo de Martins (2024) cita cinco como exemplo:

- Validação de dependências;
- Validação do modelo de ramificação (branching model);
- Integração contínua (CI);
- Cobertura de código;
- Identificação de credenciais inseridas diretamente no código (hard-coded credentials).

Caso uma validação falhe, o fluxo é interrompido até que o problema seja corrigido. O Release Process não é uma imagem Docker, é o sistema que coordena o pipeline.

#### Building System

Responsável por abstrair a complexidade da construção e do empacotamento de aplicações desenvolvidas em diferentes linguagens. A ideia é padronizar o processo, não obrigar as equipes a utilizarem a mesma linguagem.

De forma simplificada, o fluxo pode ser entendido assim:

1. O pipeline utiliza as ferramentas de build apropriadas para a tecnologia da aplicação;
2. A aplicação é construída e validada;
3. O resultado normalmente é empacotado em uma imagem Docker;
4. A versão é armazenada em um registry interno para posterior implantação.

Exemplo: uma aplicação Java pode utilizar o Gradle para gerar um JAR, enquanto uma aplicação Go gera um binário. Os dois serviços podem ser entregues no mesmo formato de imagem, mesmo tendo processos de construção diferentes.

O Docker não elimina a necessidade de compilação quando ela é necessária. Ele permite empacotar a aplicação com aquilo que ela precisa para executar. Imagens-base reutilizáveis são um exemplo de como um sistema de build pode padronizar esses ambientes; o artigo não detalha a implementação interna desse mecanismo na Fury.

Os artefatos gerados são imutáveis, ou seja, o conteúdo de uma versão já construída não é alterado. Isso facilita o reaproveitamento da versão entre ambientes sem ter que reconstruir a aplicação.

#### Compute Service

Responsável pela questão dos recursos computacionais, buscando um equilíbrio entre custo e desempenho das aplicações.

#### Deployment Service

Responsável pela orquestração das implantações. Utiliza a versão já construída para disponibilizar a aplicação no ambiente desejado, sem a necessidade de um novo build.

Algumas estratégias:

- **Blue-Green:** mantém dois ambientes, troca o tráfego para a nova versão depois da validação e permite retornar ao anterior caso ele continue disponível e compatível;
- **Canary:** disponibiliza a nova versão inicialmente para uma parte dos usuários;
- **Rolling Update:** substitui as instâncias da aplicação de forma gradual;
- **Initial:** primeira implantação de um novo scope.

A escolha depende da criticidade da aplicação e do impacto que uma possível falha pode causar.

#### Logging Service

Centraliza os logs das aplicações, facilitando a identificação de erros e o acompanhamento do comportamento dos serviços.

#### Shift Left

Não é um dos oito serviços, e sim uma prática de antecipar as verificações de qualidade e segurança. Um exemplo seria utilizar pre-commit hooks para evitar que informações sensíveis sejam enviadas ao repositório.

### Pilar 3 - Standard Pipelines

O terceiro pilar está relacionado à padronização dos critérios de qualidade e segurança, independente da linguagem ou metodologia de trabalho das equipes.

#### Stable Branch

Mesmo que uma equipe trabalhe com Gitflow e outra com Trunk-Based Development, é necessário ter uma branch estável que represente código pronto para produção.

As alterações podem ser desenvolvidas em feature branches e integradas respeitando os critérios de qualidade estabelecidos.

#### Critérios de qualidade e segurança - Building Blocks

O Mercado Livre estabelece alguns critérios para manter a estabilidade do código:

- Alta cobertura de código por testes;
- Testes funcionando corretamente;
- Utilização de bibliotecas seguras e estáveis;
- Evitar credenciais inseridas diretamente no código;
- Reduzir code smells e más práticas de desenvolvimento.

Para auxiliar na aplicação desses critérios, foram desenvolvidos componentes reutilizáveis chamados Building Blocks, que abrangem:

- Code Coverage;
- Code Quality;
- Dependencies;
- Vulnerability Assessment.

A questão é que as equipes podem utilizar ferramentas e configurações diferentes, mas precisam respeitar os padrões de qualidade da empresa. Os critérios e os Building Blocks estão relacionados, porém o artigo não especifica qual componente executa cada verificação individual.

#### Virtual Supply Chain

Seria a consolidação dessas capacidades de qualidade dentro do processo de desenvolvimento, permitindo que sejam reaproveitadas pelas diferentes equipes. O artigo também destaca a flexibilidade de configuração e o feedback contínuo dos desenvolvedores.

## 5. Infraestrutura - Docker, Kubernetes e Scopes

### Docker

Permite empacotar a aplicação e suas dependências de execução em uma imagem. O formato de distribuição passa a ser comum, mesmo quando as tecnologias utilizadas são diferentes.

### Kubernetes

É uma ferramenta de orquestração de containers. Gerencia a execução das aplicações, a escalabilidade e a recuperação de falhas.

Antes, no modelo Standard apresentado pelo grupo, cada réplica ocupava uma máquina inteira. Com Kubernetes, torna-se possível executar vários containers na mesma máquina e aproveitar melhor os recursos.

A Fury utiliza Kubernetes gerenciado em provedores como AWS (EKS) e Google Cloud (GKE). A plataforma abstrai boa parte dessa complexidade para o desenvolvedor.

Foram consideradas outras alternativas, como AWS Lambda, AWS Batch, ECS, Cloud Run e Nomad. A escolha do Kubernetes levou em consideração questões de compatibilidade, tipos de carga, multicloud e suporte da comunidade, conforme os slides do grupo.

### Scopes

São conjuntos de instâncias de uma aplicação utilizados para organizar sua execução e configuração. Podem ser utilizados para testes, demonstração, produção ou segmentação de tráfego.

Uma mesma versão pode ser implantada em diferentes scopes com configurações diferentes, mantendo o artefato original.

## 6. Organização das equipes

- Equipes de produto: responsáveis pelo desenvolvimento das funcionalidades;
- Equipes de plataforma: responsáveis pela manutenção e evolução da Fury;
- Equipes especializadas: auxiliam outras equipes em determinadas tecnologias e disponibilizam capacidades reutilizáveis.

A ideia é tratar a plataforma como um produto interno, tendo os desenvolvedores como seus usuários. Isso possui relação com o modelo apresentado no livro Team Topologies.

## 7. Resultados e casos práticos

Os números variam conforme o ano e a fonte utilizada. No artigo de Cardoso, de abril de 2024, são apresentados:

- 15 mil pessoas na equipe de tecnologia;
- Mais de 26 mil microsserviços;
- 25 mil pull requests por semana;
- 19 mil deploys por dia.

Em outubro de 2025, Orjuela apresenta uma operação com cerca de 30 mil aplicações ativas e 30 mil deploys diários. Nesse contexto, deploy não significa necessariamente uma nova versão de código, podendo envolver alterações de configuração e reimplantações.

Os slides do grupo também apresentam números de uma palestra anterior (10 mil deploys diários, aproximadamente 50 milhões de requisições por segundo e mais de 700 modelos de machine learning treinados por dia). São números reportados nos slides, não conferidos separadamente aqui.

### Caso Log4j

Em dezembro de 2021, foi descoberta uma vulnerabilidade crítica na biblioteca Log4j, conhecida como Log4Shell. A questão era como identificar e corrigir as aplicações afetadas em um ecossistema com milhares de serviços.

Segundo o material do grupo, a Fury auxiliou nessa resposta. A centralização dos processos de desenvolvimento e implantação facilita a identificação das aplicações afetadas e a distribuição das correções. Isso não significa que todas as aplicações tenham sido corrigidas de forma automática.

### FinOps

Está relacionado ao gerenciamento e à otimização dos custos da infraestrutura. Cada equipe consegue acompanhar os gastos de suas aplicações e avaliar alternativas para utilizar os recursos de forma mais eficiente.

## 8. Relação com Gerência de Configuração

- **Itens de configuração:** aplicações, repositórios, dependências, versões e configurações;
- **Controle de versão:** utilização do Git para gerenciar o histórico do código;
- **Controle de mudanças:** validações automatizadas e revisões por meio de pull requests;
- **Integração contínua:** automação de build, testes e verificações;
- **Gestão de releases:** criação, armazenamento e implantação de versões;
- **Gestão de ambientes:** utilização de scopes com configurações específicas;
- **Auditoria e rastreabilidade:** identificação das alterações e versões;
- **Padronização:** ferramentas e critérios comuns entre as equipes.

A relação principal está em conseguir controlar o ciclo de vida do software sem tirar a autonomia das equipes. O Release Process gerencia o fluxo, o Building System gera e armazena o artefato, e o Deployment Service realiza a implantação.

## 9. Visão crítica

Uma plataforma como a Fury também possui alguns problemas:

- Custo de desenvolvimento e manutenção;
- Necessidade de equipes especializadas;
- Dependência das equipes em relação à plataforma;
- Risco de limitar a utilização de novas tecnologias;
- Necessidade de evolução constante.

Outro exemplo de ferramenta é o Backstage, criado pelo Spotify e disponibilizado como open source. Ele oferece catálogo de serviços, templates, documentação e plugins, enquanto a Fury é uma plataforma interna desenvolvida de acordo com as necessidades do Mercado Livre. Não são soluções equivalentes em todas as funcionalidades.

Para empresas menores, não necessariamente seria preciso desenvolver uma plataforma completa. Já seria possível aplicar parte dessas ideias utilizando templates, pipelines padronizados e ferramentas existentes.

## 10. Conclusão

A Fury busca resolver a questão da complexidade de trabalhar com milhares de aplicações, diferentes linguagens e diferentes equipes. Ao invés de padronizar todas as tecnologias, padroniza os processos e disponibiliza ferramentas para abstrair parte dessa complexidade.

Com isso, é possível trabalhar com maior flexibilidade, mantendo critérios de segurança, qualidade, controle de versões e rastreabilidade.

## 11. Referências

### Artigos principais e complementares

- **Javi Cardoso (2024).** *Safe but flexible: the DevEx-based code management culture at Mercado Libre.* Tecnología de Mercado Libre. Artigo-base dos três pilares, Common Tooling e Standard Pipelines.
- **Juliano Marcos Martins (2024).** *The technological evolution at Mercado Libre: from the monolith to the multicloud platform.* Tecnología de Mercado Libre. Contexto histórico, criação de aplicações e Release Process.
- **Juan José Orjuela (2025).** *30.000 deployments per day? Here’s how we operate without losing our minds.* Tecnología de Mercado Libre. Building System, Deployment Service e Scopes.

### Demais referências apresentadas pelo grupo

- Martins, J. M.; Pinheiro, M. A. S.; Quadros, M. C. Artigo sobre a adoção de Kubernetes na Fury (março de 2025).
- Palestra *Scaling from 2k engineers to 12k engineers and 10k deploys per day* — Platform Engineering.
- Podcast *Conheça o Fury do Mercado Livre* — Apple Podcasts.
- Gartner. *Top Strategic Technology Trends 2023: Platform Engineering.*
- Skelton, M.; Pais, M. *Team Topologies* (2019).
- Backstage — Spotify / CNCF.
- Apache Log4j — CVE-2021-44228 (Log4Shell).

Material do grupo: *Fury: a IDP do Mercado Livre*, trabalho de Gerência de Configuração — UCS.
