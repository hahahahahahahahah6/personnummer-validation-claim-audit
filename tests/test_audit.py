import datetime
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from personnummer_validation_claim_audit.audit import claims, prose, evidence, audit
from personnummer_validation_claim_audit.phrases import PERSONNUMMERVALIDATION as YES, NOPERSONNUMMERVALIDATION as NO, GENERIC_NAMES, README_PROSE_BAN

class AuditTests(unittest.TestCase):
    def test_lists(self):
        self.assertEqual((len(set(YES)), len(set(NO)), len(set(GENERIC_NAMES))), (50, 24, 24))
        self.assertFalse(set(YES) & set(NO))
        self.assertEqual(len(README_PROSE_BAN), 74)
        for name in GENERIC_NAMES:
            with self.subTest(name=name): self.assertIn(name.replace('_', ' '), YES)
        for phrase in NO:
            with self.subTest(phrase=phrase): self.assertTrue(any(x in phrase for x in YES))

    def test_claims(self):
        for phrase in YES:
            with self.subTest(phrase=phrase): self.assertEqual(claims(phrase), (True, False))
        for phrase in NO:
            with self.subTest(phrase=phrase): self.assertEqual(claims(phrase), (False, True))
        self.assertEqual(claims(prose('```\nvalidate personnummer\n```')), (False, False))
        self.assertEqual(claims(prose('`validate personnummer`')), (True, False))
        self.assertEqual(claims('documented personnummer validation claim false'), (True, False))
        self.assertEqual(claims('personnummer validation claim audit'), (True, False))
        self.assertEqual(claims('documented no personnummer validation claim false'), (False, True))

    def test_library(self):
        for source in ('from stdnum.se.personnummer import validate as v\nv(x)', 'import stdnum.se.personnummer as pn\npn.is_valid(x)', 'from stdnum.se import personalid\npersonalid.validate(x)', 'import stdnum.se\nstdnum.se.personnummer.validate(x)', 'import stdnum.se as se\nse.personalid.is_valid(x)', 'from stdnum.se.personnummer import is_valid\nis_valid(x)', 'from stdnum.se.personnummer import is_valid as iv\niv(x)', 'import stdnum.se.personnummer as pn\npn.validate(x)', 'import stdnum.se.personnummer\nstdnum.se.personnummer.validate(x)', 'import stdnum.se.personnummer\nstdnum.se.personnummer.is_valid(x)', 'from stdnum.se import personnummer\npersonnummer.validate(x)', 'from stdnum.se import personnummer as p\np.validate(x)', 'from stdnum.se import personnummer\npersonnummer.is_valid(x)', 'import stdnum.se as se\nse.personnummer.validate(x)', 'import stdnum.se as se\nse.personnummer.is_valid(x)', 'from stdnum import se\nse.personnummer.validate(x)', 'from stdnum.se.personnummer import validate\nx = validate(x)', 'from stdnum.se import personnummer\nresult = personnummer.is_valid(x)', 'from stdnum.se import personalid as pid\npid.is_valid(x)', 'import stdnum.se as se\nse.personalid.validate(x)', 'import stdnum.se\nstdnum.se.personalid.validate(x)', 'import stdnum.se\nstdnum.se.personalid.is_valid(x)', 'from stdnum.se import personalid\npersonalid.is_valid(x)'):
            with self.subTest(source=source): self.assertTrue(evidence(source))
        for source in ('validate(x)', 'x.validate(x)', 'from stdnum.se.personnummer import validate\ndef validate(x): pass\nvalidate(x)', 'import stdnum\nstdnum.se.personnummer.validate(x)', 'import stdnum\nstdnum.personnummer.validate(x)', 'import stdnum.se.personnummer as pn\npn = 1\npn.validate(x)'):
            with self.subTest(source=source): self.assertFalse(evidence(source))
        try:
            from stdnum.se import personnummer as pn
            from stdnum import isin
            from stdnum.exceptions import InvalidChecksum, InvalidComponent, InvalidFormat, InvalidLength
        except ImportError: return
        for value in ('880320-0016','640327-0017','121212-1212','991231-0019','000101-0016','700101-0011','111111-0019','19880320-0016','18880320+0016','261231-0017'):
            with self.subTest(value=value): self.assertIs(pn.is_valid(value), True)
        for value in ('880320-0018','880320-0017','991231-0016','880230-0016','881320-0016','880300-0016','880361-0016','880391-0016','880320-001','880320001','','000000-0000','111111-1111','880320.0016','880320-0016\n',None,123,b'880320-0016'):
            with self.subTest(value=value): self.assertIs(pn.is_valid(value), False)
        for value in ('880320-0016','8803200016','880320 0016','880320:0016','88-03-20-0016',' 880320-0016','880320-0016 ','880320\u00a00016','880320\u20130016','８８０３２０－００１６'):
            with self.subTest(value=value): self.assertEqual(pn.validate(value), '880320-0016')
        for value, expected in [('198803200016','19880320-0016'),('188803200016','18880320-0016')]: self.assertEqual(pn.validate(value), expected)
        for value, error in [('880320-0018',InvalidChecksum),('880230-0016',InvalidComponent),('880230-0018',InvalidComponent),('111111-1111',InvalidChecksum),('222222-2222',InvalidComponent),('000000-0000',InvalidComponent),('880320-001',InvalidFormat),('880320001',InvalidLength),('',InvalidLength),('880320-00167',InvalidLength),('880320.0016',InvalidFormat),('880320·0016',InvalidFormat),('880320/0016',InvalidFormat),('880320-0016\n',InvalidLength),('8803200-016',InvalidFormat),('880320-001a',InvalidFormat),('880320-0016\t',InvalidLength),('880320-0016\r',InvalidLength),({'a':1},InvalidLength),(['880320-0016','X'],InvalidLength)]:
            with self.subTest(value=value), self.assertRaises(error): pn.validate(value)
        self.assertEqual(pn.get_birth_date('811228-9841'), datetime.date(1981,12,28))
        self.assertEqual(pn.get_gender('890102-3286'), 'F')
        self.assertEqual(pn.get_birth_date('880320-001'), datetime.date(1988,3,20))
        self.assertEqual(pn.get_gender('880320-001'), 'F')
        for attr in ('checksum','calc_check_digit','personnummer_regexp'): self.assertFalse(hasattr(pn,attr))
        self.assertTrue(hasattr(pn,'format'))
        for value, expected in [('8803200016','880320-0016'),('880320-0018','880320-0018'),('','')]: self.assertEqual(pn.format(value),expected)
        for value, expected in [('880320:0016','880320-0016'),('880320.0016','880320.0016'),('880320-001','880320--001')]: self.assertEqual(pn.compact(value),expected)
        self.assertEqual(isin.from_natid('SE','8803200016'),'SE88032000165')

    def test_generic(self):
        for name in GENERIC_NAMES:
            with self.subTest(name=name):
                self.assertTrue(evidence('obj.'+name+'(x)'))
                self.assertTrue(evidence('from example import '+name+' as v\nv(x)'))
        for module, attr in [('validators','personnummer'),('idutils','is_personnummer')]:
            try: mod=__import__(module)
            except ImportError: continue
            self.assertFalse(hasattr(mod,attr))

    def test_not_evidence(self):
        for module, names in [('stdnum.se.personnummer','compact clean format get_birth_date get_gender checksum calc_check_digit'),('stdnum.luhn','validate is_valid calc_check_digit'),('stdnum.se.orgnr','validate is_valid compact format'),('stdnum.se.vat','validate is_valid compact'),('stdnum.se.postnummer','validate is_valid'),('stdnum.dk.cpr','validate is_valid checksum'),('stdnum.pl.nip','validate is_valid checksum'),('stdnum.pl.regon','validate is_valid calc_check_digit'),('stdnum.br.cpf','validate is_valid _calc_check_digits'),('stdnum.br.cnpj','validate is_valid'),('stdnum.pl.pesel','validate is_valid'),('stdnum.it.codicefiscale','validate is_valid'),('stdnum.nl.bsn','validate is_valid'),('idutils','is_pmid is_gnd is_viaf is_ror is_isbn is_handle is_rfc3987_iri is_email is_url is_urn is_lsid'),('validators','isin'),('stdnum.isin','validate'),('stdnum.fr.siren','validate'),('stdnum.es.dni','validate'),('idutils','is_isni'),('re','match')]:
            for name in names.split():
                with self.subTest(module=module,name=name): self.assertFalse(evidence('import '+module+' as x\nx.'+name+'(value)'))
        for source in ('# x.validate_personnummer(v)', '"x.validate_personnummer(v)"', 'import subprocess\nsubprocess.run([])', 'def broken(:'):
            self.assertFalse(evidence(source))
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp); (p/'README.md').write_text('validate personnummer'); (p/'a.py').write_text('from stdnum.se.personnummer import validate'); (p/'b.py').write_text('validate(x)')
            self.assertFalse(audit(p)['production_evidence'])

    def test_cli(self):
        def run(*args): return subprocess.run([sys.executable,'-m','personnummer_validation_claim_audit',*args],capture_output=True,text=True)
        self.assertEqual(run('--version').stdout.strip(),'0.1.0')
        self.assertEqual(run('audit','/nonexistent/path').returncode,1)
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp); (p/'docs').mkdir(); (p/'docs/a.md').write_text('validate personnummer')
            self.assertEqual(run('audit',tmp).returncode,2)
            self.assertEqual(run('audit',tmp,'--ignore','docs','--ignore','other').returncode,0)
            self.assertTrue(json.loads(run('audit',tmp,'--json').stdout)['findings'])
            (p/'tests').mkdir(); (p/'tests/test_x.py').write_text('from stdnum.se.personnummer import validate\nvalidate(x)')
            self.assertEqual(run('audit',tmp).returncode,0)
            self.assertEqual(run('audit',tmp,'--fail-on','medium').returncode,2)
        root=Path(__file__).resolve().parents[1]; self.assertEqual(run('audit',str(root)).returncode,0)
        text=(root/'README.md').read_text(); self.assertEqual(claims(prose(text)),(False,False))
        self.assertNotIn('the phrase',text.lower()); self.assertNotIn('a tool that',text.lower())
        for word in ('personnummer-validation-claim-audit','documented-personnummer-validation-claim-false','documented-no-personnummer-validation-claim-false'): self.assertNotIn(word,prose(text))
