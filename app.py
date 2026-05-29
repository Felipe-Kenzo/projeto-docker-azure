from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
    <head>
        <title>Orbital Smart City</title>

        <style>
            body{
                background-color:#0f172a;
                color:white;
                font-family:Arial;
                margin:0;
                padding:0;
            }

            .header{
                background:#111827;
                padding:20px;
                text-align:center;
                font-size:32px;
                font-weight:bold;
            }

            .sub{
                text-align:center;
                margin-top:10px;
                color:#94a3b8;
            }

            .container{
                display:flex;
                flex-wrap:wrap;
                justify-content:center;
                margin-top:30px;
            }

            .card{
                background:#1e293b;
                width:250px;
                margin:15px;
                padding:20px;
                border-radius:15px;
                box-shadow:0 0 10px rgba(0,0,0,0.5);
            }

            .title{
                font-size:20px;
                margin-bottom:10px;
            }

            .value{
                font-size:35px;
                font-weight:bold;
            }

            .green{
                color:#22c55e;
            }

            .yellow{
                color:#eab308;
            }

            .red{
                color:#ef4444;
            }

            .footer{
                margin-top:40px;
                text-align:center;
                padding:20px;
                color:#94a3b8;
            }
        </style>
    </head>

    <body>

        <div class="header">
            Dashboard Orbital de Cidade Inteligente
        </div>

        <div class="sub">
            Monitoramento urbano com dados simulados de satélite
        </div>

        <div class="container">

            <div class="card">
                <div class="title">🚦 Trânsito</div>
                <div class="value yellow">Moderado</div>
                <p>Fluxo urbano monitorado por satélite.</p>
            </div>

            <div class="card">
                <div class="title">🌫️ Poluição</div>
                <div class="value green">Baixa</div>
                <p>Qualidade do ar estável.</p>
            </div>

            <div class="card">
                <div class="title">💡 Iluminação</div>
                <div class="value green">92%</div>
                <p>Postes funcionando corretamente.</p>
            </div>

            <div class="card">
                <div class="title">🌡️ Temperatura</div>
                <div class="value red">31°C</div>
                <p>Risco moderado de calor urbano.</p>
            </div>

            <div class="card">
                <div class="title">🚨 Alerta Urbano</div>
                <div class="value yellow">Atenção</div>
                <p>Possível congestionamento na zona sul.</p>
            </div>

            <div class="card">
                <div class="title">🛰️ Recomendação</div>
                <div class="value green">OK</div>
                <p>Reforçar transporte público em horário de pico.</p>
            </div>

        </div>

        <div class="footer">
            Projeto acadêmico - Global Solution 2026 | Indústria Espacial
        </div>

    </body>
    </html>
    """

app.run(host='0.0.0.0', port=5000)