import sys
from ting_file_management.file_management import txt_importer


def process(path_file, instance):
    def process_file():
        txt_rows = txt_importer(path_file)
        txt_data = {
            "nome_do_arquivo": path_file,
            "qtd_linhas": len(txt_rows),
            "linhas_do_arquivo": txt_rows
        }
        instance.enqueue(txt_data)
        return print(txt_data, file=sys.stdout)

    queue_size = len(instance)
    # Verifica se a fila está vazia
    if queue_size > 0:
        for i in range(queue_size):
            if instance.search(i)["nome_do_arquivo"] == path_file:
                continue
            else:
                process_file()
    else:
        process_file()


def remove(instance):
    if not len(instance):
        # Check if the queue is empty
        print("Não há elementos", file=sys.stdout)
    else:
        # Remove the first element from the queue
        file = instance.dequeue()
        data = file["nome_do_arquivo"]
        print(f"Arquivo {data} removido com sucesso", file=sys.stdout)


def file_metadata(instance, position):
    # Check if the queue is empty
    try:
        # Search for the file in the queue
        file = instance.search(position)
        print(file, file=sys.stdout)
    except IndexError:
        # If the file is not found, print an error message
        sys.stderr.write("Posição inválida")
