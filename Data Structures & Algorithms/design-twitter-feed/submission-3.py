class Twitter:

    def __init__(self):
        self.users = [] # user_ids
        self.tweets = [] # contains (tweet_id, user_id)
        self.follows = {} # adj list (followee : following person)
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets.append((tweetId, userId))

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []

        for i in range(len(self.tweets) - 1, -1, -1):
            if len(res) == 10:
                return res
            
            tweet_id, user_id = self.tweets[i]
            if user_id in self.follows.get(userId, []) or user_id == userId:
                res.append(tweet_id)
        
        return res
        
    def follow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.follows.get(followerId, set()):
            return
        
        self.follows.setdefault(followerId, set()).add(followeeId)
        
    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId not in self.follows.get(followerId, set()):
            return
        
        self.follows[followerId].remove(followeeId)
        
