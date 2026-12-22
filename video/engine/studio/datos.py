"""Version 2 data beats: a counter, bars or a timeline that build up on the voice."""


def bind(beat, resolve):
    return beat


def draw(board, a, b, beat, n):
    raise NotImplementedError


def counter(board, a, b, beat):
    raise NotImplementedError
