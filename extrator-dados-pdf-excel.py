from pathlib import Path
import re
import pandas as pd
from pypdf import PdReader

pasta_pdfs = Path.home() / "Desktop" / "PDFs"
pasta_pdfs.mkdir(exist_ok=True)

dados_extraidos = []

for arquivo in pasta_pdfs.glob("*.pdf"):
    leitor = PdReader(arquivo)
    texto_completo = ""

    for pagina in leitor.pages:
        texto_completo += pagina.extract_text() or ""
        valores = re.findall(r"R\$\s?[\d.,]+", texto_completo)
        datas = re.findall(r"\d{2}/\d{2}/\d{4}", texto_completo)

        dados_extraidos.append({
            "Arquivo": arquivo.name,
            "Primeiro_Valor_Encontrado": valores[0] if valores else "Não encontrado",
            "Primeira_Data_Encontrada": datas[0] if datas else "Não encontrado",
        }) 


if dados_extraidos:
    tabela = pd.DataFrame(dados_extraidos)
    tabela.to_excel(pasta_pdfs / "Resumo_PDFs.xlsx", index=False)
    print(f"Pronto! {len(dados_extraidos)} PDFs processados para Excel")
else:
    print(f"Coloque alguns arquivos .pdf na pasta: {pasta_pdfs}")