import unittest
from source_warnings_guard import violations
class TestSourceWarnings(unittest.TestCase):
    def fails(self,text):self.assertTrue(violations(text))
    def good(self,text):self.assertFalse(violations(text))
    def test_valid_example(self):self.good('example : True := True.intro')
    def test_comment(self):self.good('/- sorry /- admit -/ -/\n-- sorryAx\ntheorem fine : True := True.intro')
    def test_sorry(self):self.fails('example : False := by sorry')
    def test_admit(self):self.fails('example : False := by admit')
    def test_sorry_ax(self):self.fails('example : False := sorryAx False true')
    def test_suppression(self):self.fails('set_option warn.sorry false in\nexample : False := by sorry')
    def test_suppression_nested_comments(self):self.fails('set_option warn /- mask -/ . sorry false')
    def test_warning_override(self):self.fails('set_option warningAsError false')
    def test_kernel_bypass(self):self.fails('set_option debug.skipKernelTC true')
    def test_string_comment_escapes(self):self.fails('def a := "/-"\nexample : False := by sorry')
    def test_raw_comment_escapes(self):self.fails('def a := r#"/-"#\nexample : False := by sorry')
    def test_quoted_identifier(self):self.fails('def «/-» := 0\nexample : False := by sorry')
    def test_char_quote(self):self.fails('def a := \'"\'\nexample : False := by sorry')
    def test_interpolated_code_conservative(self):self.fails('def a := s!"{(by sorry : False)}"')
    def test_unterminated(self):
        with self.assertRaises(ValueError):violations('/- broken')
    def test_native_not_forbidden(self):self.good('theorem n : 1=1 := by native_decide')
if __name__=='__main__':unittest.main()
