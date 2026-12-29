class Post:
    def __init__(self, userId, tweetId):
        self.tweetId = tweetId
        self.userId = userId
        self.nxt = None
class Twitter:
    def __init__(self):
        self.following = {}
        self.feed = None

    def postTweet(self, userId: int, tweetId: int) -> None:
        post = Post(userId, tweetId)
        temp = self.feed
        post.nxt = temp
        self.feed = post
        return

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        following = self.following.get(userId, set())
        curr = self.feed
        while len(res) < 10 and curr:
            if curr.userId == userId or curr.userId in following:
                res.append(curr.tweetId)
            curr = curr.nxt

        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        following = self.following.get(followerId, set())
        following.add(followeeId)
        self.following[followerId] = following
        return
    def unfollow(self, followerId: int, followeeId: int) -> None:
        following = self.following.get(followerId, set())
        if followeeId in following:
            following.remove(followeeId)
        self.following[followerId] = following
        return
