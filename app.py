from flask import Flask, render_template, request, jsonify, Response
from azure_ai_service import AzureAIService
from masking import TextMasker
from database import DatabaseManager

app = Flask(__name__)
ai_service = AzureAIService()
db = DatabaseManager()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        user_text = request.form.get('text')
        if not user_text and request.is_json:
            user_text = request.json.get('text')

        if not user_text:
            return jsonify({"result": "Lütfen bir metin girin."}), 400

        masked_text = TextMasker.mask_sensitive_data(user_text)
        ai_result = ai_service.analyze_text(masked_text)

        record_id = db.add_record(user_text, masked_text, ai_result)

        return jsonify({
            "result": ai_result,
            "record_id": record_id
        })
    except Exception as e:
        return jsonify({"result": f"Sunucu hatası: {str(e)}"}), 500


@app.route('/stats', methods=['GET'])
def get_stats():
    records = db.get_all_records()
    total = len(records)
    total_chars = sum(len(r[1]) for r in records if r[1])
    return jsonify({"total_analyses": total, "total_chars": total_chars})


@app.route('/export/<int:record_id>')
def export_report(record_id):
    record = db.get_record_by_id(record_id)
    if not record:
        return "Kayıt bulunamadı", 404

    report_text = f"ANALİZ RAPORU\nTarih: {record[4]}\n\nOrijinal Metin:\n{record[1]}\n\nMaskelenmiş Metin:\n{record[2]}\n\nAnaliz Sonucu:\n{record[3]}"

    return Response(
        report_text,
        mimetype="text/plain",
        headers={"Content-Disposition": f"attachment;filename=rapor_{record_id}.txt"}
    )


@app.route('/history', methods=['GET'])
def history():
    records = db.get_all_records()
    return jsonify(records)


if __name__ == '__main__':
    app.run(debug=True)