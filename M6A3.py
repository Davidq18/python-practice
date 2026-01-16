# Name: David Quezada
# Student ID: 1021625
# Section: 32659
# Assignment: Module 6 Assignment 3

def make_album(artist='',album_title='',numsongs='None'):
    album_dict = {}
    album_title = ''
    while album_title != 'q':
        album_title = input("What is the title of the album (or q for quit)? ")
        if album_title == 'q':
            break
        else:
            artist = input("What is the name of the artist? ")
            album_dict['artist'] = artist
            album_dict['title'] = album_title
            album_dict['number of songs'] = numsongs
            print(album_dict)
    return album_dict



make_album()



