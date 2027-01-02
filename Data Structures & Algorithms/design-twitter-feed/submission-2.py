class Twitter:
    # Idea 1:
    #   Keep hashamp of {user:set[following]}
    #   Keep hashmap of {user:tweet}, tweet is tuple (timestamp, id)
    #   On getNewsFeed(): 
    #       fill an array with all tweets then heapify it, heappop up to 10x
    #       return the popped tweets
    #   ~this obviosuly doesn't make sense for a large large system

    def __init__(self):
        self.following = defaultdict(set)
        self.tweets    = defaultdict(list[tuple[int, int]])
        self.time      = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.time, tweetId))
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        relevantTweets = []
        
        # Tweets the user follows 
        for followee in self.following[userId]:
            for tweet in self.tweets[followee][-10:]: relevantTweets.append(tweet)
        
        # User's own tweets
        for tweet in self.tweets[userId][-10:]: relevantTweets.append(tweet)
        
        # Get top 10 tweets
        recents = [uid for _, uid in heapq.nlargest(10, relevantTweets)]
        return recents

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
