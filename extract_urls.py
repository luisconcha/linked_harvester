import re
import os

# FILE_NAME_HISTORY_XPERIUN = "history_xperium.txt"
FILE_NAME_LINKEDIN_OUTPUT = "linkedin_output_urls.txt"
FILE_NAME_LINKEDIN_NEW_URLS = "linkedin_new_urls.txt"


def find_input_file(data_dir):
    """
    Procura o primeiro arquivo .txt que não seja de saída.
    """
    for file in os.listdir(data_dir):
        if file.endswith(".txt") and file not in [
            FILE_NAME_LINKEDIN_OUTPUT,
            FILE_NAME_LINKEDIN_NEW_URLS,
        ]:
            return os.path.join(data_dir, file)
    return None


def extract_linkedin_urls(file_path):
    """
    Extrai todas as URLs do LinkedIn de um arquivo de texto.
    """
    linkedin_url_pattern = r"(?:https?:\/\/)?(?:www\.)?linkedin\.com\/[^\s]+"
    unique_urls = set()

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()
        urls = re.findall(linkedin_url_pattern, content)
        for url in urls:
            unique_urls.add(url.strip())
    except FileNotFoundError:
        print(f"Erro: O arquivo '{file_path}' não foi encontrado.")
    except Exception as e:
        print(f"Erro ao processar o arquivo: {e}")

    return unique_urls


def main():
    project_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(project_dir, "data")

    input_file_path = find_input_file(data_dir)
    output_file_path = os.path.join(data_dir, FILE_NAME_LINKEDIN_OUTPUT)
    new_urls_file_path = os.path.join(data_dir, FILE_NAME_LINKEDIN_NEW_URLS)

    if not input_file_path:
        print("Nenhum arquivo de entrada válido encontrado em 'data/'.")
        return

    print(f"Usando arquivo de entrada: {os.path.basename(input_file_path)}")

    current_urls = extract_linkedin_urls(input_file_path)

    existing_urls = set()
    if os.path.exists(output_file_path):
        try:
            with open(output_file_path, "r", encoding="utf-8") as existing_file:
                for line in existing_file:
                    existing_urls.add(line.strip())
        except Exception as e:
            print(f"Erro ao ler arquivo de saída existente: {e}")

    new_urls = sorted(current_urls - existing_urls)
    if not new_urls:
        print("Nenhuma nova URL encontrada. Nenhum arquivo foi modificado.")
        return

    try:
        with open(new_urls_file_path, "w", encoding="utf-8") as new_file:
            for url in new_urls:
                new_file.write(f"{url}\n")
        print(f"Arquivo com novas URLs criado com sucesso: {new_urls_file_path}")
    except IOError as e:
        print(f"Erro ao salvar arquivo de novas URLs: {e}")

    try:
        with open(output_file_path, "a", encoding="utf-8") as full_file:
            for url in new_urls:
                full_file.write(f"{url}\n")
        print(f"Arquivo original atualizado: {output_file_path}")
    except IOError as e:
        print(f"Erro ao atualizar arquivo principal: {e}")

    print("\nResumo:")
    print(f"Total de URLs encontradas no histórico: {len(current_urls)}")
    print(f"Novas URLs identificadas: {len(new_urls)}")


if __name__ == "__main__":
    main()
