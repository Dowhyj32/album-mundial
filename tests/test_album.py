from album_mundial.album import AlbumMundial


def test_esperanza_al_comienzo():

    album = AlbumMundial(980, 7)

    assert album.esperanza_nuevas(0) == 7


def test_esperanza_al_final():

    album = AlbumMundial(980, 7)

    assert album.esperanza_nuevas(980) == 0