import subprocess,sys,unittest
COMMANDS=["tools.strict_documents","tools.validate_release_reports","tools.validate_semantic"]
class CLIHelpTests(unittest.TestCase):
    def test_help(self):
        for m in COMMANDS:
            r=subprocess.run([sys.executable,"-m",m,"--help"],capture_output=True,text=True,timeout=10)
            self.assertEqual(r.returncode,0,r.stderr)
    def test_validation_commands_fail_closed_without_inputs(self):
        for m in COMMANDS:
            r=subprocess.run([sys.executable,"-m",m],capture_output=True,text=True,timeout=10)
            self.assertEqual(r.returncode,2,r.stderr)
            self.assertIn("BLOCKED:",r.stdout)
            self.assertNotIn("PASS:",r.stdout)
if __name__=="__main__": unittest.main()
