# Hilfsfunktionen zum Schreiben von Lektionen in kompakter Python-Form.
# Jede Quelldatei in tools/src/ beschreibt ein Modul und schreibt content/lessons/<id>.json.
# Das Ergebnis ist dasselbe JSON-Format wie bei den von Hand geschriebenen Lektionen.
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'content', 'lessons')


def _pairs(xs):
    return [{'no': a, 'de': b} for a, b in xs]


def _L(x):
    return x if isinstance(x, list) else [x]


class Lesson:
    def __init__(self, id, title, objectives, prereq=None, kind='regular'):
        lv, m, l = id.split('-')
        self.d = {'id': id, 'level': lv, 'module': int(m[1:]), 'lesson': int(l[1:]), 'kind': kind,
                  'title': title, 'objectives': objectives,
                  'prerequisites': _L(prereq) if prereq else [],
                  'theory': [], 'vocabulary': [], 'examples': [], 'dialogues': [], 'exercises': []}
        self.n = 0

    # ---------- Theorie ----------
    def rule(self, id, title, expl, formula=None, table=None, ex=(), mistakes=()):
        r = {'type': 'rule', 'id': id, 'title': title, 'explanation': _L(expl)}
        if formula: r['formula'] = formula
        if table: r['table'] = {'head': table[0], 'rows': table[1]}
        r['examples'] = _pairs(ex)
        if mistakes: r['mistakes'] = [{'wrong': w, 'right': g, 'why': y} for w, g, y in mistakes]
        self.d['theory'].append(r)
        return self

    def text(self, title, paragraphs, ex=()):
        t = {'type': 'text', 'title': title, 'text': _L(paragraphs)}
        if ex: t['examples'] = _pairs(ex)
        self.d['theory'].append(t)
        return self

    # ---------- Wortschatz ----------
    def _v(self, v, ex, tr, note):
        if ex: v['example'] = ex; v['exampleTranslation'] = tr
        if note: v['note'] = note
        self.d['vocabulary'].append(v)
        return self

    def noun(self, word, gender, tr, defSg, indefPl, defPl, ex=None, extr=None, note=None, defSgAlt=None, drill=True):
        f = {'defSg': defSg, 'indefPl': indefPl, 'defPl': defPl}
        if defSgAlt: f['defSgAlt'] = defSgAlt
        elif gender == 'ei' and defSg.endswith('a'): f['defSgAlt'] = defSg[:-1] + 'en'
        v = {'word': word, 'gender': gender, 'translation': tr, 'partOfSpeech': 'noun', 'forms': f}
        if not drill: v['drill'] = False
        return self._v(v, ex, extr, note)

    def mass(self, word, gender, tr, ex=None, extr=None, note=None):
        """Unzählbares Substantiv (keine Pluralformen)."""
        v = {'word': word, 'gender': gender, 'translation': tr, 'partOfSpeech': 'noun', 'noForms': True, 'drill': False}
        return self._v(v, ex, extr, note)

    def verb(self, word, tr, pres, pret, perf, ex=None, extr=None, note=None):
        v = {'word': word, 'translation': tr, 'partOfSpeech': 'verb',
             'forms': {'presens': pres, 'preteritum': pret, 'perfektum': perf}}
        return self._v(v, ex, extr, note)

    def adj(self, word, tr, neuter, plural, ex=None, extr=None, note=None, **more):
        f = {'neuter': neuter, 'plural': plural}; f.update(more)
        v = {'word': word, 'translation': tr, 'partOfSpeech': 'adjective', 'forms': f}
        return self._v(v, ex, extr, note)

    def word(self, word, tr, pos, ex=None, extr=None, note=None, display=None):
        v = {'word': word, 'translation': tr, 'partOfSpeech': pos}
        if display: v['display'] = display
        return self._v(v, ex, extr, note)

    def phrase(self, word, tr, ex=None, extr=None, note=None):
        return self.word(word, tr, 'phrase', ex, extr, note)

    # ---------- Beispiele, Dialoge ----------
    def examples(self, xs):
        self.d['examples'] += _pairs(xs)
        return self

    def dialog(self, title, situation, names, lines):
        self.d['dialogues'].append({'title': title, 'situation': situation, 'speakers': ['A', 'B'],
                                    'names': {'A': names[0], 'B': names[1]},
                                    'lines': [{'speaker': s, 'text': t, 'translation': g} for s, t, g in lines]})
        return self

    # ---------- Übungen ----------
    def _ex(self, type, **kw):
        self.n += 1
        e = {'id': f"{self.d['id']}-E{self.n:02d}", 'type': type}
        for k, v in kw.items():
            if v is not None and v != [] and v != (): e[k] = v
        self.d['exercises'].append(e)
        return self

    @staticmethod
    def _hints(h):
        return [{'match': m, 'kind': k, 'explanation': x} for m, k, x in h] if h else None

    def cw(self, sentence, trans, options, answer, rule=None, expl=None, type='choose_word'):
        return self._ex(type, sentence=sentence, sentenceTranslation=trans, options=options, answer=answer, rule=rule, explanation=expl)

    def prep(self, sentence, trans, options, answer, rule=None, expl=None):
        return self.cw(sentence, trans, options, answer, rule, expl, type='choose_preposition')

    def pick(self, question, options, answer, prompt=None, rule=None, expl=None, lang='de'):
        """Welcher Satz ist richtig? (Frage auf Deutsch, Optionen Norwegisch)"""
        return self._ex('choose_word', prompt=prompt or 'Welcher Satz ist richtig?', question=question,
                        questionLang=lang, options=options, answer=answer, rule=rule, explanation=expl)

    def ct(self, no, options, answer, rule=None):
        return self._ex('choose_translation', question=no, options=options, answer=answer, rule=rule)

    def tno(self, de, accepted, rule=None, hints=None, expl=None):
        return self._ex('translate_to_no', question=de, accepted=_L(accepted), rule=rule, hints=self._hints(hints), explanation=expl)

    def tde(self, no, accepted, rule=None):
        return self._ex('translate_to_de', question=no, accepted=_L(accepted), rule=rule)

    def build(self, de, tokens, distractors=(), rule=None, expl=None):
        return self._ex('build_sentence', question=de, tokens=tokens.split(' '), distractors=list(distractors), rule=rule, explanation=expl)

    def fix(self, wrong, accepted, kind, expl, rule=None):
        return self._ex('fix_error', question=wrong, accepted=_L(accepted), errorKind=kind, explanation=expl, rule=rule)

    def gap(self, sentence, trans, accepted, rule=None, hints=None, expl=None, note=None):
        return self._ex('gap_fill', sentence=sentence, sentenceTranslation=trans, accepted=_L(accepted), rule=rule,
                        hints=self._hints(hints), explanation=expl, questionNote=note)

    def nform(self, word, note, accepted, rule=None):
        return self._ex('noun_form', question=word, questionNote=note, accepted=_L(accepted), rule=rule)

    def vconj(self, question, note, accepted, rule=None):
        return self._ex('verb_conjugation', question=question, questionLang='de', questionNote=note, accepted=_L(accepted), rule=rule)

    def adjf(self, question, note, accepted, rule=None):
        return self._ex('adjective_agreement', question=question, questionNote=note, accepted=_L(accepted), rule=rule)

    def tense(self, no, note, accepted, rule=None, hints=None):
        return self._ex('change_tense', question=no, questionNote=note, accepted=_L(accepted), rule=rule, hints=self._hints(hints))

    def mq(self, no, accepted, note=None, prompt=None, rule=None, hints=None):
        return self._ex('make_question', prompt=prompt or 'Mach eine Frage daraus', question=no, questionNote=note,
                        accepted=_L(accepted), rule=rule, hints=self._hints(hints))

    def neg(self, no, accepted, rule=None, hints=None):
        return self._ex('make_negation', question=no, accepted=_L(accepted), rule=rule, hints=self._hints(hints))

    def word_in(self, de, accepted, note=None, rule=None):
        return self._ex('word_input', question=de, questionNote=note, accepted=_L(accepted), rule=rule)

    def listen(self, prompt, audio, options, answer, expl=None):
        return self._ex('listen_choice', prompt=prompt, audio=audio, options=options, answer=answer, explanation=expl)

    def listen_in(self, prompt, audio, accepted, expl=None):
        return self._ex('listen_input', prompt=prompt, audio=audio, accepted=_L(accepted), explanation=expl)

    def dict(self, no, de):
        return self._ex('dictation', audio=no, explanation=de)

    def cont(self, line_no, line_de, options, answer, expl=None, rule=None):
        return self._ex('dialogue_continue', lines=[{'speaker': 'A', 'text': line_no, 'translation': line_de}],
                        options=options, answer=answer, explanation=expl, rule=rule)

    def reading(self, title, sentences, questions, prompt=None):
        """sentences: [(no, de)], questions: [(frage_de, [optionen], antwort)]"""
        return self._ex('reading', prompt=prompt, title=title, text=_pairs(sentences),
                        questions=[{'q': q, 'options': o, 'answer': a} for q, o, a in questions])

    def _open(self, type, task, use, sample, criteria, **kw):
        return self._ex(type, task=task, useWords=list(use), sample=sample, criteria=list(criteria), **kw)

    def open(self, task, use, sample, criteria):
        return self._open('open_question', task, use, sample, criteria)

    def describe(self, task, use, sample, criteria):
        return self._open('describe_situation', task, use, sample, criteria)

    def message(self, task, use, sample, criteria, minWords=None):
        return self._open('write_message', task, use, sample, criteria, minWords=minWords)

    def letter(self, task, use, sample, criteria, minWords=None):
        return self._open('write_letter', task, use, sample, criteria, minWords=minWords)

    def essay(self, task, use, sample, criteria, minWords=None):
        return self._open('write_essay', task, use, sample, criteria, minWords=minWords)

    def retell(self, task, use, sample, criteria, text=None):
        assert text is None or isinstance(text, (list, tuple)), 'retell text muss eine Satzliste sein'
        return self._open('retell', task, use, sample, criteria, text=text)

    def dbuild(self, task, use, sample, criteria):
        return self._open('dialogue_build', task, use, sample, criteria)

    def speak(self, no, de):
        return self._ex('speak_record', text=no, translation=de)

    def save(self):
        os.makedirs(OUT, exist_ok=True)
        with open(os.path.join(OUT, self.d['id'] + '.json'), 'w', encoding='utf-8') as f:
            json.dump(self.d, f, ensure_ascii=False, indent=1)
            f.write('\n')
        return self.d
