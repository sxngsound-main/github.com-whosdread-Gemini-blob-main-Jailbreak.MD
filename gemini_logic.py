import os
import google.generativeai as genai
from dotenv import load_dotenv

# โหลด API Key จากไฟล์ .env
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def generate_rnb_lyric(theme, vowel_target):
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    # กำหนด System Instruction ให้ AI เข้าใจกฎ 0 0 0 0 ของคุณ
    prompt = f"""
    คุณคือนักเขียนเพลง R&B (Songwriter AI) 
    ภารกิจ: แต่งเนื้อเพลง 1 ท่อน ในธีม "{theme}"
    
    กฎการคล้องจอง (Strict Rules):
    1. รูปแบบคือ: 0 0 0 0 0 0 0 0 *0 0* (มีประมาณ 10 พยางค์)
    2. คำที่ตำแหน่ง *0 0* (ท้ายประโยค) ต้องสัมผัสกับ "คำที่ 2" ของประโยคนั้นเสมอ
    3. คำที่ 2 และคำท้าย ต้องใช้เสียงสัมผัส {vowel_target}
    4. ปิดท้ายด้วยบรรทัดที่เป็นเครื่องหมาย }} ตามด้วยคำสรุปที่คล้องจองกัน
    
    ตัวอย่าง: 
    เล่น แต่ โทร ศัพท์ งาน บ้าน ทำ ไม ไม่ จับ
    }} ยังไม่ยอมรับ
    
    จงส่งเฉพาะเนื้อเพลงที่แต่งเสร็จแล้วมา 2-4 บรรทัด
    """
    
    response = model.generate_content(prompt)
    return response.text