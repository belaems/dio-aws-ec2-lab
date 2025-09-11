#dio-aws-ec2-lab#

Este repositório foi criado como parte do Bootcamp Santander Code Girls, com o objetivo de consolidar conhecimentos em AWS, especialmente no gerenciamento de instâncias EC2.

Aqui você encontrará:

Anotações de estudo

Insights adquiridos durante as práticas

Um diagrama de arquitetura AWS para um projeto fictício de e-commerce

Documentação para servir de material de apoio em futuras implementações

#ANOTAÇÔES#

  AWS
  Plataforma de serviços em nuvem da Amazon que oferece soluções de computação, armazenamento, banco de dados, redes e muito mais.

  Computação em Nuvem
  Permite acessar recursos de TI pela internet sob demanda, sem precisar investir em infraestrutura física. Funciona com servidores remotos que fornecem processamento, armazenamento e serviços.
  
  EC2
  Serviço da AWS que disponibiliza máquinas virtuais (instâncias) escaláveis na nuvem para rodar aplicações.
  
  Otimização de Recursos AWS
  Práticas para reduzir custos e aumentar a eficiência, como escolher o tipo certo de instância, usar escalabilidade automática e gerenciar armazenamento.
  
  Armazenamento na Nuvem com Amazon EBS e S3
  
    EBS: armazenamento em bloco, ligado a instâncias EC2.
    
    S3: armazenamento de objetos, usado para guardar arquivos de forma escalável e segura.
    
  AMI (Amazon Machine Image)
  Imagem que contém sistema operacional, pacotes e configurações para criar novas instâncias EC2.
  
  EBS (Elastic Block Store)
  Disco virtual persistente para EC2, que mantém dados mesmo após desligar a instância.
  
  Diagrama de Arquitetura
  Representação visual da infraestrutura em nuvem, mostrando serviços, conexões e fluxos de dados. Serve para planejar, documentar e entender o ambiente de TI.
  
  #INSIGHTS#
  
  Durante as práticas foi possível notar que houve uma atualização na plataforma da AWS. Com isso, o passo a passo exibido nos vídeos está desatualizado, mas os conceitos seguem atuais.

#DESAFIO#

  O objetivo deste desafio é praticar os conceitos aprendidos em aula e documentar o processo em um repositório no GitHub, utilizando um caso de uso prático: uma aplicação de e-commerce hospedada na AWS.
  
  Arquitetura da Solução
  
  O diagrama abaixo representa a arquitetura proposta para um e-commerce escalável na AWS:

  ![alt text](Diagrama-drawio.png)

  Fluxo
  
  Usuário → Route 53 → CloudFront → Load Balancer → EC2/Beanstalk → RDS + S3 → Monitoramento com CloudWatch
  
  Componentes
  
  Usuário
  Cliente que acessa a aplicação pelo computador, celular ou tablet.
  
  Route 53 (DNS)
  
  Serviço de DNS gerenciado.
  
  Traduz o domínio (ex.: minhaloja.com) para o endereço da aplicação.
  
  Suporta roteamento inteligente.
  
  CloudFront (CDN)
  
  Rede de entrega de conteúdo.
  
  Faz cache de imagens e páginas estáticas.
  
  Garante maior velocidade para o cliente em qualquer localização.
  
  Load Balancer
  
  Distribui as requisições entre múltiplas instâncias (EC2/Beanstalk).
  
  Evita sobrecarga em um único servidor.
  
  Garante alta disponibilidade e escalabilidade.
  
  EC2 / Elastic Beanstalk (App Web)
  
  Onde roda a aplicação de e-commerce (frontend + backend).
  
  EC2: controle total do servidor.
  
  Elastic Beanstalk: deploy automatizado, escalabilidade e gerenciamento simplificado.
  
  Amazon RDS (Banco de Dados)
  
  Banco de dados relacional gerenciado (MySQL, PostgreSQL, Aurora etc.).
  
  Armazena informações de usuários, produtos, pedidos e pagamentos.
  
  Inclui backups automáticos e replicação.
  
  Amazon S3 (Armazenamento)
  
  Armazenamento de objetos.
  
  Usado para salvar imagens de produtos, relatórios e comprovantes.
  
  Seguro, escalável e de baixo custo.
  
  CloudWatch (Monitoramento)
  
  Monitora métricas (CPU, tráfego, erros).
  
  Emite alertas e pode acionar Auto Scaling.
  
  Resumo do Fluxo
  
  O usuário acessa o site do e-commerce.
  
  O Route 53 resolve o domínio e direciona para o CloudFront.
  
  O CloudFront entrega conteúdos estáticos em cache.
  
  O Load Balancer distribui requisições para a aplicação no EC2/Beanstalk.
  
  A aplicação interage com o RDS (dados) e o S3 (imagens/arquivos).
  
  Todo o ambiente é monitorado pelo CloudWatch.
  
  Exemplo
  
  No arquivo exemplo.py foi feito um breve código em Python para exemplificar como seria feito o consumo conforme o diagrama.
