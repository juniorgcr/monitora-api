import requests
import time

def check_api_status(api_url):
    """
    Verifica o status de uma API fazendo uma requisição GET.

    Args:
        api_url (str): A URL da API para verificar.

    Returns:
        requests.Response or None: O objeto de resposta se a requisição for bem-sucedida,
                                   None em caso de erro.
    """
    try:
        response = requests.get(api_url, timeout=10)
        return response
    except requests.exceptions.RequestException as e:
        print(f"Erro ao tentar conectar com a API: {e}")
        return None

def main():
    """
    Função principal que pede a URL da API e a testa 3 vezes em intervalos de 15 segundos.
    """
    api_url = input("Digite a URL da API que deseja monitorar: ")

    if not api_url.startswith(('http://', 'https://')):
        api_url = 'http://' + api_url
        print(f"URL inválida. Adicionando 'http://'. URL para teste: {api_url}")

    results = []
    for i in range(3):
        print(f"\n--- Teste {i+1} de 3 ---")
        response = check_api_status(api_url)
        
        if response is not None:
            if response.status_code == 200:
                result_text = f"API: {api_url} | Status: API comunicando com sucesso | Horário: {time.strftime('%Y-%m-%d %H:%M:%S')}"
                print(result_text)
                results.append(True)
            else:
                result_text = f"API: {api_url} | Status: Falha na comunicação | Status Code: {response.status_code} | Horário: {time.strftime('%Y-%m-%d %H:%M:%S')}"
                print(result_text)
                results.append(False)
        else:
            result_text = f"API: {api_url} | Status: Falha na comunicação. Não foi possível conectar. | Horário: {time.strftime('%Y-%m-%d %H:%M:%S')}"
            print(result_text)
            results.append(False)

        if i < 2:  # Não esperar após o último teste
            time.sleep(15)

    print("\n--- Resultado Final ---")
    success_count = results.count(True)
    if success_count == 3:
        print("Todos os 3 testes de comunicação com a API foram bem-sucedidos.\n")
    elif success_count > 0:
        print(f"{success_count} de 3 testes de comunicação com a API foram bem-sucedidos.")
    else:
        print("Nenhum dos 3 testes de comunicação com a API obteve sucesso.")
    print("Teste encerrado.")

if __name__ == "__main__":
    main()
