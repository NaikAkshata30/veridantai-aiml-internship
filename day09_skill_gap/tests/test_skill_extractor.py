from day09_skill_gap.skill_extractor import extract_skills


def test_detects_c_programming():
    assert "C" in extract_skills("I know C programming.")


def test_distinguishes_c_cpp_and_csharp():
    skills = extract_skills("I know C++ and C#.")
    assert "C++" in skills
    assert "C#" in skills
    assert "C" not in skills


def test_detects_r_language():
    assert "R" in extract_skills("Experience with R language.")


def test_does_not_detect_ordinary_r():
    assert "R" not in extract_skills("I am ready for the role.")


def test_distinguishes_nodejs_and_javascript():
    skills = extract_skills("Experienced in Node.js and JavaScript.")
    assert "Node.js" in skills
    assert "JavaScript" in skills


def test_does_not_detect_go_in_ordinary_words():
    assert "Go" not in extract_skills("I am going to work on this project.")


def test_detects_golang():
    assert "Go" in extract_skills("Experienced in Golang.")


def test_empty_text_returns_empty_list():
    assert extract_skills("") == []


def test_non_string_input_returns_empty_list():
    assert extract_skills(None) == []
    
def test_detects_go_in_experienced_in_go():
    assert "Go" in extract_skills("Experienced in Go.")


def test_detects_go_in_experience_with_go():
    assert "Go" in extract_skills("Experience with Go.")


def test_detects_r_in_comma_separated_skill_list():
    skills = extract_skills("Python, R and SQL.")
    assert "Python" in skills
    assert "R" in skills
    assert "SQL" in skills


def test_does_not_detect_go_in_ordinary_sentence():
    assert "Go" not in extract_skills("I am going to work on this project.")