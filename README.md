# 🛰️ ip-tracker-cli

![demo](https://media.giphy.com/media/3ohzdYJK1wAdPWVk88/giphy.gif)

### 🔎 Ferramenta de Geolocalização de IP via Terminal

`ip-tracker-cli` é uma ferramenta em Python para consultar informações geográficas e técnicas de qualquer endereço IP ou domínio, usando API pública gratuita com visualização estilizada tipo terminal hacker.

---

## 🚀 Funcionalidades

- Consulta IPs ou domínios em tempo real
- Usa API pública (ip-api)
- Visual bonito com a biblioteca `rich`
- Dados detalhados: país, cidade, latitude, ISP, etc.

---

## 📥 Instalação

```bash
git clone https://github.com/seuuser/ip-tracker-cli.git
cd ip-tracker-cli
pip install -r requirements.txt
```

---

## 🛠️ Como usar

```bash
python ip-tracker.py 8.8.8.8
```

Ou para um domínio:

```bash
python ip-tracker.py google.com
```

---

## 📦 Requisitos

- Python 3.7+
- `requests`
- `rich`

---

## ⚠️ Aviso

Essa ferramenta usa uma API gratuita e tem limite de consultas por minuto. Para uso intensivo, considere APIs pagas como ipinfo.io ou ipstack.com.

---

## 📡 Sobre

Criada para fins educacionais, OSINT e demonstração de geolocalização por IP.
