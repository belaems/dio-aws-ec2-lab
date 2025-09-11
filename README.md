🖥️ dio-aws-ec2-lab

Este repositório foi criado como parte do Bootcamp Santander Code Girls, com o objetivo de consolidar conhecimentos em AWS, especialmente no gerenciamento de instâncias EC2.

Aqui você encontrará:

✅ Anotações de estudo

✅ Insights adquiridos durante as práticas

✅ Um diagrama de arquitetura AWS para um projeto fictício de e-commerce

✅ Documentação para servir de material de apoio em futuras implementações

🎯 Desafio

O objetivo deste desafio é praticar os conceitos aprendidos em aula e documentar o processo em um repositório no GitHub, utilizando um caso de uso prático: uma aplicação de e-commerce hospedada na AWS.

🏗️ Arquitetura da Solução

O diagrama abaixo representa a arquitetura proposta para um e-commerce escalável na AWS:

📌 Fluxo:
Usuário → Route 53 → CloudFront → Load Balancer → EC2/Beanstalk → RDS + S3 → Monitoramento com CloudWatch

🔹 Componentes
👤 Usuário

Cliente que acessa a aplicação pelo computador, celular ou tablet.

🌐 Route 53 (DNS)

Serviço de DNS gerenciado.

Traduz o domínio (ex.: minhaloja.com) para o endereço da aplicação.

Suporta roteamento inteligente.

⚡ CloudFront (CDN)

Rede de entrega de conteúdo.

Faz cache de imagens e páginas estáticas.

Garante maior velocidade para o cliente em qualquer localização.

⚖️ Load Balancer

Distribui as requisições entre múltiplas instâncias (EC2/Beanstalk).

Evita sobrecarga em um único servidor.

Garante alta disponibilidade e escalabilidade.

🖥️ EC2 / Elastic Beanstalk (App Web)

Onde roda a aplicação de e-commerce (frontend + backend).

EC2: controle total do servidor.

Elastic Beanstalk: deploy automatizado, escalabilidade e gerenciamento simplificado.

🗄️ Amazon RDS (Banco de Dados)

Banco de dados relacional gerenciado (MySQL, PostgreSQL, Aurora etc.).

Armazena informações de usuários, produtos, pedidos e pagamentos.

Inclui backups automáticos e replicação.

📦 Amazon S3 (Armazenamento)

Armazenamento de objetos.

Usado para salvar imagens de produtos, relatórios e comprovantes.

Seguro, escalável e de baixo custo.

📊 CloudWatch (Monitoramento)

Monitora métricas (CPU, tráfego, erros).

Emite alertas e pode acionar Auto Scaling.

🚀 Resumo do Fluxo

O usuário acessa o site do e-commerce.

O Route 53 resolve o domínio e direciona para o CloudFront.

O CloudFront entrega conteúdos estáticos em cache.

O Load Balancer distribui requisições para a aplicação no EC2/Beanstalk.

A aplicação interage com o RDS (dados) e o S3 (imagens/arquivos).

Todo o ambiente é monitorado pelo CloudWatch.
