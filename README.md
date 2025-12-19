# Monitor de Status de API

Este é um script simples em Python para verificar a saúde e a comunicação de uma API. O script faz um número configurado de tentativas de requisição para uma URL de API especificada e informa o status de cada tentativa.

## Funcionalidades

- Solicita a URL da API para o monitoramento.
- Realiza 3 tentativas de comunicação em intervalos de 15 segundos.
- Exibe o status de cada tentativa em tempo real:
    - **Sucesso**: Se a API retornar o status code 200.
    - **Falha**: Se a API retornar qualquer outro status code ou se houver um erro de conexão.
- Ao final, exibe um resumo dos resultados.

## Como Usar

1. **Pré-requisitos:**
   - Ter o Python 3 instalado.
   - Ter a biblioteca `requests` instalada. Se não tiver, instale com o comando:
     ```shell
     pip install requests
     ```

2. **Executar o script:**
   - Abra um terminal no diretório `monitoraAPI`.
   - Execute o script com o comando:
     ```shell
     python api_test.py
     ```

3. **Informa a URL:**
   - Quando solicitado, digite a URL completa da API que você deseja testar e pressione Enter.

## Exemplo de Saída

```
Digite a URL da API que deseja monitorar: https://api.github.com

--- Teste 1 de 3 ---
API: https://api.github.com | Status: API comunicando com sucesso | Horário: 2023-10-27 10:30:00

--- Teste 2 de 3 ---
API: https://api.github.com | Status: API comunicando com sucesso | Horário: 2023-10-27 10:30:15

--- Teste 3 de 3 ---
API: https://api.github.com | Status: API comunicando com sucesso | Horário: 2023-10-27 10:30:30

--- Resultado Final ---
Todos os 3 testes de comunicação com a API foram bem-sucedidos.
Teste encerrado.
```
