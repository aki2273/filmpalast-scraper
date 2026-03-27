from bs4 import BeautifulSoup

html_code = '''
<article class="liste glowliste  rb" style="height: 331px; width: 166px;">
    <cite>
        <h2 class="rb" style="height: 61px;">
            <a href="//filmpalast.to/stream/rogue-river" class="rb" title="Rogue River" style="height: 61px;">Rogue River</a>
        </h2>
    </cite>
    <div>
        <img src="https://filmpalast.to/themes/downloadarchive/images/star_on.png" border="0" width="10" alt="">
        <img src="https://filmpalast.to/themes/downloadarchive/images/star_on.png" border="0" width="10" alt="">
        <img src="https://filmpalast.to/themes/downloadarchive/images/star_on.png" border="0" width="10" alt="">
        <img src="https://filmpalast.to/themes/downloadarchive/images/star_on.png" border="0" width="10" alt="">
        <img src="https://filmpalast.to/themes/downloadarchive/images/star_on.png" border="0" width="10" alt="">
        <img src="https://filmpalast.to/themes/downloadarchive/images/star_off.png" border="0" width="10" alt="">
        <img src="https://filmpalast.to/themes/downloadarchive/images/star_off.png" border="0" width="10" alt="">
        <img src="https://filmpalast.to/themes/downloadarchive/images/star_off.png" border="0" width="10" alt="">
        <img src="https://filmpalast.to/themes/downloadarchive/images/star_off.png" border="0" width="10" alt="">
        <img src="https://filmpalast.to/themes/downloadarchive/images/star_off.png" border="0" width="10" alt="">
        <small class="rb">&nbsp;22&nbsp;Stimmen</small>
    </div>
    <a href="//filmpalast.to/stream/rogue-river" title="Rogue River"> <img width="236px" height="338px" src="/files/movies/315/rogue-river.jpg" class="cover-opacity" alt="stream Rogue River" style="height: 231px; width: 156px;"></a>
</article>
'''

# Create BeautifulSoup object from the HTML code
soup = BeautifulSoup(html_code, 'html.parser')

# Extract movie name
movie_name = soup.find('a', class_='rb').text
print('Movie name:', movie_name)

# Extract movie rating
rating_count = html_code.count('star_on')
print('Rating count:', rating_count)
