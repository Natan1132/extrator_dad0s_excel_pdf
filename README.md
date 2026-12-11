# Natan
# 📄 Extrator de Dados de PDF para Excel

Automação em Python que lê múltiplos documentos em PDF (como boletos, recibos e notas fiscais), extrai automaticamente datas e valores financeiros usando Expressões Regulares (Regex) e exporta tudo organizado para uma planilha Excel (`.xlsx`).

## 🚀 Problema resolvido
Elimina o trabalho manual de abrir dezenas de PDFs um por um para digitar valores e datas de vencimento em planilhas de controle financeiro.

## 🛠️ Tecnologias utilizadas
- **Python 3**
- **pypdf** (leitura e extração de texto de documentos PDF)
- **Regex (`re`)** (identificação de padrões como `R$` e datas `DD/MM/AAAA`)
- **Pandas & OpenPyXL** (estruturação dos dados e geração do relatório Excel)

## ▶️ Como usar
1. Instale as bibliotecas necessárias:
   ```bash
   pip install pypdf pandas openpyxl
   ```
2. Coloque os arquivos `.pdf` dentro da pasta `PDFs` criada na Área de Trabalho.
3. Execute o script:
   ```bash
   python leitor_pdfs.py
   ```
4. O arquivo `Resumo_PDFs.xlsx` será gerado automaticamente na mesma pasta.
