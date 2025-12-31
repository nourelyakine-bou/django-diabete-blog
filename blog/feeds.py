from django.contrib.syndication.views import Feed
from .models import Post

class LatestPostsFeed(Feed):
    title = "Blog Sensibilisation au Diabète"
    link = "/blog/"
    description = "Nouveaux articles sur la prévention et la gestion du diabète"

    def items(self):
        return Post.published.all()[:10]

    def item_title(self, item):
        return item.title

    def item_description(self, item):
        return item.body[:200]