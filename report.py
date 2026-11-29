
from html import escape
from pathlib import Path

from main import analyze_text


def generate_report(input_file="sample.txt", output_file="report.html"):
    text = Path(input_file).read_text(encoding="utf-8")
    result = analyze_text(text)

    html = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Text Analyzer Report</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                max-width: 700px;
                margin: 50px auto;
                background: #f4f6f9;
                color: #222;
            }}
            .card {{
                background: white;
                padding: 25px;
                border-radius: 12px;
                box-shadow: 0 2px 10px #ddd;
            }}
            h1 {{ color: #2563eb; }}
            .stat {{
                padding: 12px;
                margin: 10px 0;
                background: #eff6ff;
                border-radius: 8px;
            }}
        </style>
    </head>
    <body>
        <div class="card">
            <h1>Text Analysis Report</h1>
            <div class="stat">Characters: {result['characters']}</div>
            <div class="stat">Words: {result['words']}</div>
            <div class="stat">Unique words: {result['unique_words']}</div>
            <div class="stat">Most common word:
                {escape(str(result['most_common']))}</div>
        </div>
    </body>
    </html>
    """

    Path(output_file).write_text(html, encoding="utf-8")
    print(f"Report successfully created: {output_file}")


if __name__ == "__main__":
    generate_report()
