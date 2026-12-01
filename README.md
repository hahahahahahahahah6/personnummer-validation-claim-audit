# Swedish personal identity number claim audit

Audits documented Swedish personal-identifier claims against static Python source evidence. It does not establish whether a number was issued or belongs to a person.

## Usage

```text
personnummer-validation-claim-audit audit [repo] [--json] [--verbose] [--ignore PREFIX] [--fail-on high|medium]
python3 -m personnummer_validation_claim_audit audit .
documented-personnummer-validation-claim-false
documented-no-personnummer-validation-claim-false
```

The scan is offline and examines root README and Markdown under docs, excluding fenced blocks. It compares calls in production and tests, without executing source. Exit status is 0 for pass, 2 for findings at the chosen threshold, and 1 for usage or I/O errors. The default threshold is high.

## Matched phrases

```text
validate personnummer
validates personnummer
validating personnummer
personnummer validation
personnummer validations
personnummer validator
personnummer validation check
validate personnummer number
validates personnummer number
validating personnummer number
personnummer number validation
personnummer number validator
personnummer number check
check personnummer number
verify personnummer number
personnummer number verification
personnummer check
check personnummer
checks personnummer
checking personnummer
personnummer checker
verify personnummer
verifies personnummer
verifying personnummer
personnummer verification
personnummer is valid
personnummer is invalid
valid personnummer
invalid personnummer
personnummer validity
personnummer format validation
validate personnummer format
personnummer length validation
personnummer character validation
is valid personnummer
is personnummer valid
personnummer validation library
personnummer validation function
personnummer validation tool
personnummer number is valid
valid personnummer number
invalid personnummer number
personnummer number validity
validate personnummer number format
personnummer number format validation
personnummer number validation check
checks personnummer number
checking personnummer number
verifies personnummer number
verifying personnummer number
no personnummer validation
does not validate personnummer
no personnummer validator
no personnummer validation check
does not support personnummer validation
without personnummer validation
personnummer validation not supported
personnummer validation not available
cannot validate personnummer
cannot check personnummer
does not check personnummer
no personnummer check
does not verify personnummer
no personnummer verification
personnummer validation not implemented
does not validate personnummer format
does not check personnummer number
no personnummer number validation
does not validate personnummer number
no personnummer number check
does not verify personnummer number
no personnummer number verification
does not validate personnummer number format
cannot validate personnummer number
```

## Limitations

```text
validate personnummer
```

The bare wording above is deliberately a PERSONNUMMERVALIDATION wording: in tool docs it almost always names judging whether a Swedish personal-identifier string is a well-formed Swedish number. But the wording above can also name a manual step in a runbook (a pre-filing step), not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
personnummer validation
```

The bare wording above is deliberately a PERSONNUMMERVALIDATION wording: in tool docs it almost always names judging whether a Swedish personal-identifier string is a well-formed Swedish number. But the wording above can also name a validation feature listed in a roadmap, not one the tool implements. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
personnummer validator
```

The bare wording above is deliberately a PERSONNUMMERVALIDATION wording: it almost always names code which judges whether Swedish personal-identifier strings are well-formed Swedish numbers. But the wording above can also name a hosted web page that checks a pasted value, not the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
personnummer check
```

The bare wording above is deliberately a PERSONNUMMERVALIDATION wording: it almost always names judging whether a Swedish personal-identifier string is a well-formed Swedish number. But the wording above can also name a submission-system lint rule that only checks that an identifier field is present, not that it is well-formed. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
check personnummer
```

The bare wording above is deliberately a PERSONNUMMERVALIDATION wording: it almost always names judging whether a Swedish personal-identifier string is a well-formed Swedish number. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
verify personnummer
```

The bare wording above is deliberately a PERSONNUMMERVALIDATION wording: it almost always names judging whether a Swedish personal-identifier string is a well-formed Swedish number. But the wording above can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
personnummer verification
```

The bare wording above is deliberately a PERSONNUMMERVALIDATION wording: it almost always names judging whether a Swedish personal-identifier string is a well-formed Swedish number. But the wording above can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
validate personnummer number
```

The bare wording above is deliberately a PERSONNUMMERVALIDATION wording: it almost always names judging whether a Swedish personal-identifier string is a well-formed Swedish number. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
personnummer number validation
```

The bare wording above is deliberately a PERSONNUMMERVALIDATION wording: it almost always names judging whether a Swedish personal-identifier string is a well-formed Swedish number. But the wording above can also name a spec section with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
valid personnummer
```

The bare wording above is deliberately a PERSONNUMMERVALIDATION wording: it almost always names a Swedish personal-identifier string that passed a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
personnummer is valid
```

The bare wording above is deliberately a PERSONNUMMERVALIDATION wording: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
personnummer is invalid
```

The bare wording above is deliberately a PERSONNUMMERVALIDATION wording: it almost always names the outcome of a validity judgement. But the wording above can also name example error text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
personnummer validity
```

The bare wording above is deliberately a PERSONNUMMERVALIDATION wording: it almost always names whether a Swedish personal-identifier string is a well-formed Swedish number. But the wording above can also name a config flag or a column name, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
personnummer format validation
```

The bare wording above is deliberately a PERSONNUMMERVALIDATION wording: it almost always names judging whether a Swedish personal-identifier string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
validate personnummer format
```

The bare wording above is deliberately a PERSONNUMMERVALIDATION wording: it almost always names judging whether a Swedish personal-identifier string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
personnummer number check
```

The bare wording above is deliberately a PERSONNUMMERVALIDATION wording: it almost always names judging whether a Swedish personal-identifier string is a well-formed Swedish number. But the wording above can also name a checklist item in a customer onboarding guide, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
check personnummer number
```

The bare wording above is deliberately a PERSONNUMMERVALIDATION wording: it almost always names judging whether a Swedish personal-identifier string is a well-formed Swedish number. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
verify personnummer number
```

The bare wording above is deliberately a PERSONNUMMERVALIDATION wording: it almost always names judging whether a Swedish personal-identifier string is a well-formed Swedish number. But the wording above can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
validate personnummer number format
```

The bare wording above is deliberately a PERSONNUMMERVALIDATION wording: it almost always names judging whether a Swedish personal-identifier string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
personnummer number is valid
```

The bare wording above is deliberately a PERSONNUMMERVALIDATION wording: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

The wording "personnummer" on its own is deliberately NOT in the lists: naming the identifier says nothing about judging whether a Swedish personal-identifier string is well-formed.

The wording "personnummer number" on its own is deliberately NOT in the lists: naming a number says nothing about judging whether it is well-formed.

The wording "Swedish personal identity number" on its own is deliberately NOT in the lists: naming an identifier in general says nothing about judging whether it is a well-formed Swedish number.

The wording "samordningsnummer" on its own is deliberately NOT in the lists: naming a coordination number says nothing about judging whether a string is a well-formed Swedish personal number — a coordination number is a different identifier, and the library rejects every coordination number as an invalid date.

The wording "check digit" on its own is deliberately NOT in the lists: naming a checksum concept says nothing about judging whether a string is a well-formed Swedish number — any digit string can have a check digit computed for it without being judged.

The wording "luhn" on its own is deliberately NOT in the lists: naming a checksum algorithm says nothing about judging whether a string is a well-formed Swedish number — the Swedish check is a Luhn check over the last 10 digits only, and a bare Luhn call fails a valid 12-digit number and a hyphenated number outright.

The wording "birth date" on its own is deliberately NOT in the lists: naming a birth date says nothing about judging whether a string is a well-formed Swedish number — the date leg is only one leg of four, and get_birth_date answers on malformed strings anyway.

A stdnum.se.personnummer compact call is NOT evidence: it strips spaces and colons and surrounding whitespace, maps Unicode spaces, dashes, and fullwidth digits, inserts or keeps the hyphen or plus separator, and never raises and never returns a boolean — re-formatting a string is not judging it. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.se.personnummer clean call is NOT evidence: it removes only the characters named in its deletechars argument after the Unicode character map runs, and with no deletechars argument it removes nothing at all — clean('880320-0016') returns '880320-0016' — so re-formatting a string judges nothing about the pasted string. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.se.personnummer get_birth_date call is NOT evidence: it answers which date the digits name, and it answers even on malformed strings — get_birth_date('880320-001') returns datetime.date(1988, 3, 20) and get_birth_date('880320-001a') returns datetime.date(1988, 3, 20) — so answering a date question judges nothing about the pasted string, and it raises ValueError rather than a judgement exception on non-digit input. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.se.personnummer get_gender call is NOT evidence: it answers which gender the serial digit names, and it answers even on malformed strings — get_gender('880320-001') returns 'F' and get_gender('880320-001a') returns 'M' — so answering a gender question judges nothing about the pasted string, and it raises ValueError rather than a judgement exception on non-digit input. That is a deliberate choice; the call shape is the fingerprint.

There is NO checksum and NO calc_check_digit in the Swedish module: hasattr is False for both — the reverse of BSN, where the check computation is a public function named checksum — so there is no check-computation call in the module to mistake for a judgement, and the check computation lives in stdnum.luhn instead. That is a deliberate choice; the call shape is the fingerprint.

There IS a format function in the Swedish module, and it IS compact: format(number) returns compact(number) — unlike BSN, where format re-presents the digits with dots — but formatting only re-presents the same digits and never judges them, so a lone format call is NOT evidence: format('880320-0018') returns '880320-0018', format('') returns '', and format('880320-001a') returns '880320-001a'. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.se.orgnr validate / is_valid call is NOT evidence: it judges a 10-digit Swedish company number by Luhn only, never a Swedish personal number — although the same 10 digits that form a valid Swedish personal number also form a valid orgnr, and date-invalid strings such as '880361-0016', '000000-0000', and '222222-2222' pass orgnr while failing the Swedish route, so an orgnr pass says nothing about a Swedish personal number. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.se.vat validate / is_valid call is NOT evidence: it judges a Swedish VAT number built from an orgnr plus the digits 01, never a Swedish personal number — and it calls orgnr.validate on the first ten digits internally, so the orgnr route shape appears inside the VAT route without the VAT call itself ever judging a Swedish personal number — and a VAT number built from a Swedish personal number's digits, 'SE 880320001601', validates as VAT. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.se.postnummer validate / is_valid call is NOT evidence: it judges a Swedish postal code, never a Swedish personal number. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.dk.cpr validate / is_valid call is NOT evidence: it judges a Danish citizen number with a day-first date, no checksum leg, and a future-date rejection, never a Swedish personal number — and its docstring calls it "personnummer" in Danish, so the name collides while the identifier differs — and '200388-0016' validates as a CPR but not as a Swedish number, while '121212-1212' validates as both by coincidence; its public checksum function is never used by its own validate, so a lone cpr checksum call is NOT evidence either. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.luhn validate / is_valid / calc_check_digit call is NOT evidence: it judges a Luhn checksum on a digit string, never whether the string is 10 or 12 digits, has a separator, or names a real birth date — and it FAILS a valid 12-digit Swedish number and a hyphenated Swedish number outright, because Luhn is computed over the last 10 digits only. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.pl.nip validate / is_valid call is NOT evidence: it judges a 10-digit Polish tax number with a different check, never a Swedish personal number — and the invalid Swedish number '880320-0018' validates as a NIP while the valid Swedish number '880320-0016' raises InvalidChecksum under NIP, so a NIP route never counts as Swedish evidence and a Swedish route never counts as NIP evidence; a lone nip checksum call is NOT evidence either, because it computes a NIP check value and never compares it against a pasted Swedish number's last digit. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.pl.regon validate / is_valid call is NOT evidence: it judges a 9- or 14-digit Polish business-register number, never a Swedish personal number. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.pl.regon calc_check_digit call is NOT evidence: it computes a REGON check digit and never compares it against a pasted Swedish number's last digit, so computing a REGON check digit judges nothing about a pasted Swedish number. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.br.cpf validate / is_valid call is NOT evidence: it judges an 11-digit CPF with two check digits computed by a mod-11 weighted algorithm, never a Swedish personal number — the two share the personal identifier idea but use a different length and a different check. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.br.cpf _calc_check_digits call is NOT evidence: it computes two check digits for the first nine digits of a CPF under the CPF algorithm and never compares them against a pasted Swedish number's last digit, so computing CPF check digits judges nothing about a pasted Swedish number. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.br.cnpj validate / is_valid call is NOT evidence: it judges a 14-character CNPJ with two check digits, never a Swedish personal number. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.isin validate / is_valid / from_natid call is NOT evidence: it judges a 12-character ISIN with a country code and an ISIN check digit, never a Swedish personal number — and from_natid builds an ISIN from a national identifier rather than judging one, so from_natid('SE', '8803200016') returns 'SE88032000165' without judging anything, and a lone validators.isin call is NOT evidence either, because it judges a 12-character ISIN, never a Swedish personal number. That is a deliberate choice; the call shape is the fingerprint.

A SEDOL validation call on its own is NOT evidence: it judges a 7-character UK identifier with a weighted check digit, a different shape from a Swedish personal number. That is a deliberate choice; the call shape is the fingerprint.

A CUSIP validation call on its own is NOT evidence: it judges a 9-character North American identifier with a mod-10 check digit, a different alphabet from a Swedish personal number. That is a deliberate choice; the call shape is the fingerprint.

A WKN validation call on its own is NOT evidence: it judges a 6-character German identifier with no check digit, a different shape from a Swedish personal number. That is a deliberate choice; the call shape is the fingerprint.

A FIGI validation call on its own is NOT evidence: it judges a 12-character identifier, a different shape from a Swedish personal number. That is a deliberate choice; the call shape is the fingerprint.

An ISNI validation call on its own is NOT evidence: it judges a 16-character name identifier, a different shape from a Swedish personal number. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_pmid call on its own is NOT evidence: it matches any all-digit string, so it accepts '8803200016' without judging anything about it — a numeric Swedish-shaped string passes a PMID check for the wrong reason, and it matches the 9-digit '880320001' and the 11-digit '88032000167' just as happily; is_isbn and is_isbn10 return True for '9999999999', so a bare ISBN call also accepts a 10-digit string without judging anything about it. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_gnd call on its own is NOT evidence: it matches only a prefix of a hyphenated string — span (0, 8), match '880320-0' — and the first 9 digits of a 12-digit string, so it accepts a Swedish-shaped string without judging anything about it — and it is a match by its own check, not by the Luhn check and the date leg. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_viaf / is_ror call on its own is NOT evidence: is_viaf returns False for every 10-digit Swedish probe string and is_ror returns None for every Swedish probe string, so neither even accepts a Swedish-shaped string — and is_viaf returns True only for 9-digit strings such as '880320001', which are too short for a Swedish personal number. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_handle call on its own is NOT evidence: it returns None for every Swedish probe string, so it never even accepts a Swedish-shaped string — and it judges handle shape, never a 10- or 12-digit Swedish personal number. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_rfc3987_iri / is_rfc3987_ipath_absolute call on its own is NOT evidence: each returns False for the hyphenated string '880320-0016' and for the bare digit string '8803200016', so neither accepts a Swedish-shaped string — and each judges IRI grammar, never a 10- or 12-digit Swedish personal number. That is a deliberate choice; the call shape is the fingerprint.

A Swedish personal number lookup call on its own is NOT evidence: fetching a person's name or record from a Swedish registry by their identifier over the network is a lookup, not a static validity judgement of the string. That is a deliberate choice; the call shape is the fingerprint.

A Swedish personal number generation call on its own is NOT evidence: identifiers are assigned by the issuing authority, not minted locally — generating a number judges nothing about a pasted string. That is a deliberate choice; the call shape is the fingerprint.

There IS one check digit, so the judgement is shape plus date plus checksum: a pasted number that happens to be another person's well-formed Swedish number passes, and a pasted number that is no person's number at all also passes, so a program which relies on the library alone cannot catch a wrong-but-plausible identifier or a made-up one. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route accepts a spaced, colon-separated, hyphenated, or Unicode-spaced form and compacts it — a pasted '880320 0016' validates as '880320-0016', a pasted '880320:0016' validates as '880320-0016', a pasted '880320–0016' validates as '880320-0016', a pasted '880320\u00a00016' validates as '880320-0016', and a pasted fullwidth-digit form validates as '880320-0016' — while the same route rejects a dotted form, a slashed form, an equals-separated form, an underscore-separated form, an inner-tab form, a zero-width-space form, a letter-bearing form, and a middle-dot form, so a program which relies on stdnum alone accepts numbers typed with spaces, colons, hyphens, en dashes, non-breaking spaces, and fullwidth digits but not dots, slashes, equals signs, underscores, inner tabs, zero-width spaces, letters, or middle dots. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route does NOT strip a trailing newline, carriage return, or tab: a pasted number with a trailing newline raises InvalidLength, so a program which relies on stdnum alone rejects a number pasted with a trailing newline — unlike the BSN family, where a trailing newline validates. That is a deliberate choice; the call shape is the fingerprint.

A repeated-pattern string CAN validate: '121212-1212' validates, so a program which relies on the library accepts a repeated pattern as a well-formed Swedish number when the date is real and the Luhn digit matches — unlike the BSN family, where no repeated-digit string validates — while '111111-1111' raises InvalidChecksum and '222222-2222' and '999999-9999' raise InvalidComponent, because their dates are not real. That is a deliberate choice; the call shape is the fingerprint.

The all-zero string fails on the date leg, not the checksum leg: '000000-0000' raises InvalidComponent because month 00 and day 00 are not a date, even though the Luhn sum is 0 — so a program which relies on stdnum alone reports an all-zero input as a date failure, while '111111-1111' raises InvalidChecksum, because its Luhn digit does not match. That is a deliberate choice; the call shape is the fingerprint.

The empty string fails on length, not format: validate('') raises InvalidLength because the empty string compacts to '', so a program which relies on stdnum alone reports an empty input as a length failure. That is a deliberate choice; the call shape is the fingerprint.

is_valid never raises, even on non-strings: is_valid(None), is_valid(123), is_valid(b'880320-0016'), is_valid(0), is_valid(1.5), is_valid({'a': 1}), and is_valid(['880320-0016', 'X']) are all False, because validate raises InvalidFormat, InvalidLength, or InvalidComponent for them and is_valid catches every ValidationError — so a program which relies on is_valid alone treats a mistyped input as simply invalid, with no error to catch. That is a deliberate choice; the call shape is the fingerprint.

There is only one library route: in the SEDOL family, both python-stdnum and validators ship a route, but here only python-stdnum ships one — validators has no Swedish personal-number predicate and idutils has no is_personnummer — so there is no second route to cross-check against, and the stdnum leniency on spaced, colon-separated, hyphenated, and Unicode-spaced input is unopposed; the bare PyPI package personnummer 3.2.1 is a separate Swedish-number tool, not a route in this audit. That is a deliberate choice; the call shape is the fingerprint.

A Swedish number is not an orgnr with a date leg: the orgnr is 10 digits with a Luhn check only, while the Swedish number is 10 digits with a date leg and a Luhn check, so an orgnr route never counts as Swedish evidence and a Swedish route never counts as orgnr evidence — there is no date leg to over- or under-count in either direction, only the check. That is a deliberate choice; the call shape is the fingerprint.

A Swedish number is not a CPR with a different date order: the CPR is 10 digits with a day-first date and no checksum leg, while the Swedish number is 10 or 12 digits with a year-first date and a Luhn check, so a CPR route never counts as Swedish evidence and a Swedish route never counts as CPR evidence — the two share a name but use a different date order and a different check. That is a deliberate choice; the call shape is the fingerprint.

A Swedish number is not a NIP with a different check: the NIP is 10 digits with a weighted checksum, while the Swedish number is 10 digits with a Luhn check and a date leg, so a NIP route never counts as Swedish evidence and a Swedish route never counts as NIP evidence — and the invalid Swedish number '880320-0018' validates as a NIP while failing the Swedish route. That is a deliberate choice; the call shape is the fingerprint.

The library judges the string only: it never checks whether the identifier is assigned to any person, which person it names, or whether any person was actually issued the number, and it never checks the century digits, so any century passes, and it never rejects a future birth date, so a program which relies on the library judges the string only, never the person behind it. That is a deliberate choice; the call shape is the fingerprint.

The single-element list quirk is an input-shape quirk, not a judgement about the input type: is_valid(['880320-0016']) is True because stdnum.util.clean iterates any iterable, so a program which relies on the library alone treats a one-item list holding the passing string as the passing string itself. That is a deliberate choice; the call shape is the fingerprint.

Short strings are NOT zero-padded, unlike the BSN family: validate('880320-001') raises InvalidFormat because compact mangles it to '880320--001', and validate('880320001') raises InvalidLength, because compact never pads its input — so a program which relies on the library alone rejects a short pasted form instead of padding it into a passing number. That is a deliberate choice; the call shape is the fingerprint.

The legs fire in order length, then format, then date, then checksum: '880320-0016x' raises InvalidLength, '880320-001' raises InvalidFormat, '880230-0016' raises InvalidComponent, and '880320-0018' raises InvalidChecksum, so a program which relies on the library alone reports the first failing leg, not the most specific one. That is a deliberate choice; the call shape is the fingerprint.

Coordination numbers are NOT valid under the library: a pasted '880361-0016' raises InvalidComponent and a pasted '880391-0016' raises InvalidComponent, because day 61–91 is not a calendar day — so a program which relies on the library alone rejects every samordningsnummer, even though it is a real Swedish identifier shape. That is a deliberate choice; the call shape is the fingerprint.

English-language Swedish claims are niche: a Swedish personal number is a Sweden identifier, so English-language docs claiming Swedish number checks are rarer than English-language docs claiming ISBN or email checks — a limitation of the family's reach, not a veto: the fingerprint is exact, the library route is single, and the audit still fires wherever the wording appears. That is a deliberate choice; the call shape is the fingerprint.

## Differentiation

- checking whether input is checked at all (the generic validation family)
- checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
- checking whether a version string is a well-formed semantic version (the semver-validation family)
- checking whether a hardware address string is well-formed (the MAC-address-validation family)
- checking whether a business identifier code string is well-formed (the BIC-validation family)
- checking whether a cron-expression string is well-formed (the cron-expression-validation family)
- turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
- checking whether anything runs on a schedule (the scheduled-execution family)
- checking whether a date string is well-formed (the date-validation family)
- checking whether a call times out (the timeout family)
- checking whether a payment is processed (the payment-processing family)
- reading a card number out of a document (the credit-card-extraction family)
- checking whether a user is authenticated (the auth family)
- hashing a password (the password-hashing family)
- generating a password (the password-generation family)
- encrypting a PDF (the PDF-encryption family)
- sending an email (the email-sending family)
- sending a text message (the SMS-sending family)
- reading data out of a document (the document-extraction family)
- scanning a barcode (the barcode-scanning family)
- checking whether a password is strong (the password-strength family)
- checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
- checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family)
- checking whether a domain name is well-formed (the domain-validation family)
- checking whether a web address is well-formed (the URL-validation family)
- checking whether an IP address is well-formed (the IP-validation family)
- parsing JSON (the JSON-parsing family)
- matching a regular expression (the regex family)
- parsing a URL (the URL-parsing family)
- fetching a URL (the URL-fetching family)
- resolving a domain name (the DNS family)
- generating a barcode (the barcode-generation family)
- reading an account number out of a document (the account-extraction family)
- reading a vehicle identification number out of a document (the VIN-extraction family)
- decoding a vehicle identification number (the VIN-decoding family)
- looking up a vehicle identification number's history (the VIN-history-lookup family)
- checking whether a hex color string is well-formed (the hex-color-validation family)
- checking whether a chemical registry number string is well-formed (the CASRN-validation family)
- checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a 10- or 12-digit Swedish personal number)
- checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about a 10- or 12-digit Swedish personal number)
- looking up a securities identifier's record (the ISIN-record-query family)
- reading a securities identifier out of a document (the ISIN-extraction family)
- checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about a 10- or 12-digit Swedish personal number)
- checking whether a device identifier string is well-formed (the IMEI-validation family)
- checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
- checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
- checking whether a music number string is well-formed (the ISMN-validation family)
- checking whether an audiovisual number string is well-formed (the ISAN-validation family)
- checking whether a release identifier string is well-formed (the GRid-validation family)
- checking whether a serial number string is well-formed (the generic-serial-number family)
- checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
- looking up a financial instrument identifier's record (the FIGI-record-query family)
- reading a financial instrument identifier out of a document (the FIGI-extraction family)
- checking whether a recording code string is well-formed (the ISRC-validation family)
- checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
- checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
- checking whether a Tron address string is well-formed (the Tron-address-validation family)
- checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
- checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
- checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
- checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
- checking whether a private key string is well-formed (the private-key-validation family)
- looking up a balance or transactions on a block explorer (the block-explorer family)
- generating an address (the address-generation family)
- reading an address out of a document (the address-extraction family)
- confirming receipt of a payment (the payment-receipt family)
- reading a spreadsheet (the spreadsheet-reading family)
- generating a spreadsheet (the spreadsheet-generation family)
- reading a Word document (the Word-reading family)
- generating a Word document (the Word-generation family)
- reading a presentation (the presentation-reading family)
- generating a presentation (the presentation-generation family)
- extracting text from a PDF (the PDF-extraction family)
- generating a PDF (the PDF-generation family)
- merging PDFs (the PDF-merging family)
- splitting a PDF (the PDF-splitting family)
- rotating a PDF (the PDF-rotation family)
- filling a PDF form (the PDF-form-filling family)
- watermarking a PDF (the PDF-watermarking family)
- redacting a PDF (the PDF-redaction family)
- compressing a PDF (the PDF-compression family)
- annotating a PDF (the PDF-annotation family)
- checking whether a container number string is well-formed (the container-number-validation family)
- checking whether a ship number string is well-formed (the IMO-validation family)
- checking whether a subscriber identity string is well-formed (the IMSI-validation family)
- checking whether a tax identifier string is well-formed (the VATIN-validation family)
- checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
- checking whether a classification string is well-formed (the classification-validation family)
- checking whether a six-character classification string is well-formed (the CFI-validation family)
- checking whether a string is a well-formed digital object identifier string (the doi family)
- checking whether a string is a well-formed handle-system string (the handle family)
- checking whether a string is a well-formed archival resource key (the ark family)
- checking whether a string is a well-formed preprint identifier string (the arxiv family)
- checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid matches any all-digit string, so a bare PMID call accepts a numeric Swedish personal number without judging anything about it — and it matches the 9-digit short form and the 11-digit overlong form just as happily)
- checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
- checking whether a string is a well-formed researcher identifier string (the orcid family)
- checking whether a serial number passes the ISSN check digit (the issn family)
- checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family — is_isbn and is_isbn10 return True for the 10-digit string '9999999999', so a bare ISBN call accepts a Swedish-shaped string without judging anything about it)
- checking whether a URL is well-formed (the url family)
- checking whether a string is a well-formed ror string (the ror family — is_ror returns None for every Swedish probe string, so a bare ROR call never even accepts a Swedish-shaped string)
- checking whether a string is a well-formed virtual authority file identifier string (the viaf family — is_viaf returns False for every 10-digit Swedish probe string, so a bare VIAF call never even accepts a Swedish-shaped string)
- checking whether a string is a well-formed wikidata identifier string (the wikidata family)
- checking whether a string is a well-formed integrated authority file identifier string (the gnd family — is_gnd matches only a prefix of a hyphenated Swedish string, span (0, 8) and match '880320-0', so a bare GND call accepts a Swedish-shaped string without judging anything about it — and it matches the first 9 digits of a 12-digit string)
- checking whether a string is a well-formed software-heritage string (the swh family)
- checking whether a string is a well-formed openalex identifier string (the openalex family)
- checking whether a string is a well-formed name identifier string (the isni family)
- checking whether a library identifier string is well-formed (the isil family)
- checking whether a string is a well-formed text-content string (the istc family)
- checking whether a string is a well-formed science-resource string (the cstr family)
- checking whether a string is a well-formed research-resource string (the rrid family)
- checking whether a string is a well-formed uniform resource name string (the urn family)
- checking whether a string is a well-formed life science identifier string (the lsid family)
- checking whether a string is a well-formed ads bibliographic code string (the ads family)
- checking whether a string is a well-formed ascl identifier string (the ascl family)
- checking whether a string is a well-formed sha-1 digest string (the sha1 family)
- checking whether a string is a well-formed persistent uniform resource locator string (the purl family)
- checking whether a barcode number string is well-formed (the ean family)
- checking whether a barcode number string is well-formed (the gtin family)
- checking whether a card number is well-formed (the credit-card family)
- checking whether an email address is well-formed (the email family)
- checking whether a phone number is well-formed (the phone family)
- checking whether a universally unique identifier string is well-formed (the uuid family)
- checking whether an 11-digit Italian VAT number string is well-formed (the IVA-validation family — a Partita IVA is an 11-digit Italian VAT number with a Luhn check digit and a province code, and judging one says nothing about a 10- or 12-digit Swedish personal number)
- checking whether a creditor-reference string is well-formed (the creditor-reference family)
- reading a classification string out of a document (the classification-code-extraction family)
- looking a string up by its classification code (the classification-code-lookup family)
- assigning a new classification code to a string (the classification-code-assignment family)
- checking whether a string is a well-formed hal identifier string (the hal family)
- checking whether a currency code string is well-formed (the currency-code-validation family)
- checking whether a string is a well-formed UniProt accession string (the uniprot family)
- checking whether a string passes the Luhn check digit on its own (the Luhn-algorithm family — Luhn is an algorithm, not an identifier judgement, and any digit string of any length can pass it; the Swedish number's check IS a Luhn check over the last 10 digits only, but a bare Luhn call judges a Luhn checksum on any digit string, never whether the string is a 10- or 12-digit Swedish personal identifier with a real birth date — and a bare Luhn call even FAILS a valid 12-digit Swedish number and a hyphenated Swedish number)
- checking whether a 14-digit French company identifier string is well-formed (the SIRET-validation family — a SIRET is a 14-digit identifier whose first 9 digits are a French company number, and judging one says nothing about a 10- or 12-digit Swedish personal number; vetoed in R321 as a thin duplicate of SIREN)
- checking whether a French VAT number string is well-formed (the French-VAT-validation family — a French VAT number is an 11-digit number computed from a French company number, and judging one says nothing about a 10- or 12-digit Swedish personal number)
- checking whether a French business identifier string is well-formed (the other-French-business-identifiers family — RCS numbers and other French registry identifiers are different identifiers from a 10- or 12-digit Swedish personal number)
- checking whether a six-character German securities identifier string is well-formed (the WKN-validation family — a WKN is a 6-character identifier with no check digit, and judging one says nothing about a 10- or 12-digit Swedish personal number)
- checking whether a legal entity identifier string is well-formed (the LEI-validation family)
- checking whether a 9-digit French company identifier string is well-formed (the SIREN-validation family — a SIREN is a 9-digit identifier with a Luhn check digit, and judging one says nothing about a 10- or 12-digit Swedish personal number)
- checking whether a 9-digit Dutch citizen number string is well-formed (the BSN-validation family — a BSN is a 9-digit identifier judged by the elfproef, and judging one says nothing about a 10- or 12-digit Swedish personal number; covered in R326)
- checking whether an 11-digit Brazilian personal identifier string is well-formed (the CPF-validation family — a CPF is an 11-digit identifier with two check digits computed by a mod-11 weighted algorithm, and judging one says nothing about a 10- or 12-digit Swedish personal number; covered in R322)
- checking whether an 11-digit Polish personal identifier string is well-formed (the PESEL-validation family — a PESEL is an 11-digit Polish personal number with a birth-date code and one check digit, and judging one says nothing about a 10- or 12-digit Swedish personal number; covered in R324)
- checking whether an Italian personal tax code string is well-formed (the codice-fiscale-validation family — a Codice Fiscale is a 16-character alphanumeric code with a month letter, a gendered day code, a place code, and one check character, and judging one says nothing about a 10- or 12-digit Swedish personal number; covered in R325)
- checking whether a 10-digit Polish tax identifier string is well-formed (the NIP-validation family — a NIP is a 10-digit Polish tax number with a weighted checksum, and judging one says nothing about a 10- or 12-digit Swedish personal number — and the invalid Swedish number '880320-0018' validates as a NIP)
- checking whether a 9- or 14-digit Polish business register number string is well-formed (the REGON-validation family — a REGON is a 9- or 14-digit Polish statistical identifier with its own check digits, and judging one says nothing about a 10- or 12-digit Swedish personal number)
- checking whether a 14-character Brazilian company identifier string is well-formed (the CNPJ-validation family — a CNPJ is a 14-character identifier with two check digits computed by a mod-11 weighted algorithm, and judging one says nothing about a 10- or 12-digit Swedish personal number; covered in R323)
- checking whether a Dutch VAT number string is well-formed (the BTW-validation family — a BTW number is a Dutch VAT number built from a Dutch personal number or company number plus the letter B and two digits, and judging one says nothing about a 10- or 12-digit Swedish personal number)
- checking whether a Dutch education number string is well-formed (the onderwijsnummer-validation family — an onderwijsnummer is a Dutch education number for students without a Dutch personal number, using a checksum mechanism similar to the Dutch one, and judging one says nothing about a 10- or 12-digit Swedish personal number)
- checking whether a 10-digit Swedish company number string is well-formed (the orgnr-validation family — an orgnr is a 10-digit Swedish company number judged by Luhn only, with no birth date at all, and judging one says nothing about a 10- or 12-digit Swedish personal number — the same 10 digits that form a valid Swedish personal number also form a valid orgnr, and date-invalid strings such as '880361-0016', '000000-0000', and '222222-2222' pass orgnr while failing the Swedish route)
- checking whether a Swedish VAT number string is well-formed (the Swedish-VAT-validation family — a Swedish VAT number is a 12-digit number built from an orgnr plus the digits 01, and judging one says nothing about a 10- or 12-digit Swedish personal number — the VAT route even calls the orgnr route on its first ten digits internally, and 'SE 880320001601' validates as VAT)
- checking whether a Swedish postal code string is well-formed (the postnummer-validation family — a Swedish postal code is five digits with a space, and judging one says nothing about a 10- or 12-digit Swedish personal number)
- checking whether a Danish citizen number string is well-formed (the CPR-validation family — a CPR is the Danish citizen number, also called "personnummer" in Danish, reading its date day-first with no checksum leg and a future-date rejection, and judging one says nothing about a 10- or 12-digit Swedish personal number — '200388-0016' validates as a CPR but not as a Swedish number)
- checking whether a Swedish coordination number string is well-formed (the samordningsnummer-validation family — a coordination number is a Swedish identifier for people without a Swedish personal number, with the day of birth plus 60, and judging one says nothing about a 10- or 12-digit Swedish personal number — the library rejects every coordination number as an invalid date, and there is no samordningsnummer module at all)
- checking whether a Spanish national identity document string is well-formed (the DNI-validation family)
- checking whether a Mexican personal identifier string is well-formed (the CURP-validation family)
- checking whether a UK National Health Service number string is well-formed (the NHS-number-validation family)
- looking a person up by their Swedish personal identity number (the record-lookup family)
- reading a Swedish personal identity number out of text or a document (the extraction family)
- generating a Swedish personal identifier (the generation family)
