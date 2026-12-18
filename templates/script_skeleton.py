"""<Topic>: lesson script for video-toolkit.
Check:   python3 $VT/tools/validate_script.py script.py --banned banned-words.txt
Length:  VT_SCRIPT=script.py python3 $VT/lesson/lesson.py total
Full schema: $VT/docs/SCRIPT_SCHEMA.md. Working example: $VT/examples/web-page-demo/script.py"""

def B(say, **ev):
    """One beat: `say` is what changes on screen. Optional: nar (spoken text if different), note (a short revision
    point; not drawn, use it to write the part's quick recap), show (index of the card or item to reveal)."""
    d = dict(say=say); d.update(ev); return d

TOPIC = dict(logo='TOPIC', subtitle='Full title of the video', tagline='One short line under the title',
             character='preetham',          # the creator's own character, or None. Never another creator's character.
             parts=[('part1', 'First part', '#38A3F0'),
                    ('part2', 'Second part', '#FF8A3D'),
                    ('quiz', 'Quiz', '#9B6BDF')],
             intro_color='#38A3F0', title_art=None, recap_end='Now you know!')

SCENES = [
dict(id='intro', kind='title', ch='intro', bg='#EAF6FF', icon='globe', title='Full title of the video',
     chips=[('First part', '#38A3F0'), ('Second part', '#FF8A3D'), ('Quiz', '#9B6BDF')],
     beats=[B("A question that makes the viewer curious."),
            B("What this video covers, in one spoken sentence.")]),

dict(id='ch1', kind='chapter', ch='part1', bg='#DDF2FF', num='Part 1', title='First part', accent='#38A3F0',
     items=['Idea one', 'Idea two', 'Idea three'],
     beats=[B("Part one: what it is about.")]),

# A process: draw='flow'. Dates: 'timeline'. A loop: 'cycle'. A stack: 'layers'. Kinds of something: 'tree'.
# Parts of one object: 'labelled'. Several things side by side: kind='cards'. Two things compared: kind='compare'.
dict(id='steps', kind='diagram', draw='flow', ch='part1', bg='#EAF6FF', title='Short scene title',
     data=dict(direction='down', items=[
        dict(label='Step one', text='a few words'),
        dict(label='Step two', text='a few words'),
        dict(label='Step three', text='a few words')]),
     beats=[
  B("One or two spoken sentences about step one.", note='Step one: a few words'),
  B("One or two spoken sentences about step two.", note='Step two: a few words'),
  B("One or two spoken sentences about step three.", note='Step three: a few words')]),

# Every part ends with a quick recap: beat 0 is the intro, then one beat per item with show=<item number>.
dict(id='rc1', kind='partrecap', ch='part1', bg='#EAF6FF', sub='Part 1: First part', title='Quick recap: First part',
     items=['Step one: the key point in a short line', 'Step two: the key point in a short line',
            'Step three: the key point in a short line'],
     beats=[B("Quick recap of part one."),
            B("Step one, in one spoken sentence.", show=0),
            B("Step two, in one spoken sentence.", show=1),
            B("Step three, in one spoken sentence.", show=2)]),

dict(id='ch2', kind='chapter', ch='part2', bg='#FFE6BD', num='Part 2', title='Second part', accent='#FF8A3D',
     items=['Idea four', 'Idea five'],
     beats=[B("Part two: what it is about.")]),

# ... the scenes of part two, then its own quick recap (kind='partrecap'), like rc1 above.

dict(id='q1', kind='quiz', ch='quiz', bg='#F1E8FF', n=1, q='A question about the video?',
     opts=['Wrong answer', 'Right answer', 'Wrong answer', 'Wrong answer'], ans=1,
     beats=[B("Quick question: the question, spoken."), B("The answer, with the reason.")]),

dict(id='recap', kind='recap', ch='quiz', bg='#FFF4DE', title='Quick recap', items=[
        ('First part', 'the main point in a few words', '#38A3F0', 'globe'),
        ('Second part', 'the main point in a few words', '#FF8A3D', 'check')],
     beats=[B("Recap of part one.", show=0), B("Recap of part two.", show=1)]),
]
