class Twitter:

    def __init__(self):
        self.time = 0
        self.tweets = {} # user_id : (time, tweet_id)
        self.follows = {} # user_id : set(user_ids they follow)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets.setdefault(userId, []).append((self.time, tweetId))
        self.time -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        min_heap = []

        friends = self.follows.get(userId, set()) | {userId}

        for friend in friends:
            if friend not in self.tweets:
                continue

            idx = len(self.tweets[friend]) - 1
            time, tweet_id = self.tweets[friend][idx]
            min_heap.append((time, tweet_id, friend, idx))
        
        heapq.heapify(min_heap)

        while min_heap and len(res) < 10:
            time, tweet_id, friend, idx = heapq.heappop(min_heap)

            res.append(tweet_id)
            if idx > 0:
                time, tweet_id = self.tweets[friend][idx - 1]
                heapq.heappush(min_heap, (time, tweet_id, friend, idx - 1))
        
        return res


    def follow(self, followerId: int, followeeId: int) -> None:
        self.follows.setdefault(followerId, set()).add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.follows and followeeId in self.follows[followerId]:
            self.follows[followerId].remove(followeeId)
