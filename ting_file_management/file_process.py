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
    """Aqui irá sua implementação"""


def file_metadata(instance, position):
    """Aqui irá sua implementação"""
