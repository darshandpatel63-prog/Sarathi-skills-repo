import io,json,zipfile,unittest,docx,openpyxl,pptx,pypdf
from reportlab.pdfgen import canvas
def buf(save):
    b=io.BytesIO(); save(b); b.seek(0); return b
class T(unittest.TestCase):
    def test_docx(s):
        d=docx.Document(); d.add_paragraph('hello'); s.assertEqual(docx.Document(buf(d.save)).paragraphs[0].text,'hello')
    def test_xlsx_formula_kept(s):
        w=openpyxl.Workbook(); w.active['A1']='=1+1'; s.assertEqual(openpyxl.load_workbook(buf(w.save)).active['A1'].value,'=1+1')
    def test_pptx(s):
        p=pptx.Presentation(); p.slides.add_slide(p.slide_layouts[0]).shapes.title.text='hi'
        s.assertEqual(pptx.Presentation(buf(p.save)).slides[0].shapes.title.text,'hi')
    def test_pdf(s):
        b=io.BytesIO(); c=canvas.Canvas(b); c.drawString(50,50,'hello'); c.save(); b.seek(0)
        s.assertIn('hello',pypdf.PdfReader(b).pages[0].extract_text())
    def test_json(s): s.assertEqual(json.loads(json.dumps({'a':'007'}))['a'],'007')
    def test_zip(s):
        b=io.BytesIO()
        with zipfile.ZipFile(b,'w') as z: z.writestr('a.txt','x')
        s.assertEqual(zipfile.ZipFile(b).read('a.txt'),b'x')
if __name__=='__main__': unittest.main()
