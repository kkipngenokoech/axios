import pytest
from datetime import datetime
from src.core.database import Database
from src.core.models import User, Post, Comment


@pytest.fixture
def db():
    return Database()


@pytest.fixture
def sample_user(db):
    return db.create_user("testuser", "test@example.com")


@pytest.fixture
def sample_post(db, sample_user):
    return db.create_post("Test Post", "This is a test post", sample_user.id)


class TestUserOperations:
    def test_create_user(self, db):
        user = db.create_user("testuser", "test@example.com")
        assert isinstance(user, User)
        assert user.id == 1
        assert user.username == "testuser"
        assert user.email == "test@example.com"
        assert user.is_active is True
        assert isinstance(user.created_at, datetime)

    def test_get_user(self, db, sample_user):
        retrieved_user = db.get_user(sample_user.id)
        assert retrieved_user == sample_user

    def test_get_nonexistent_user(self, db):
        user = db.get_user(999)
        assert user is None

    def test_get_user_by_username(self, db, sample_user):
        user = db.get_user_by_username("testuser")
        assert user == sample_user

    def test_get_user_by_nonexistent_username(self, db):
        user = db.get_user_by_username("nonexistent")
        assert user is None

    def test_get_all_users(self, db):
        user1 = db.create_user("user1", "user1@example.com")
        user2 = db.create_user("user2", "user2@example.com")
        users = db.get_all_users()
        assert len(users) == 2
        assert user1 in users
        assert user2 in users


class TestPostOperations:
    def test_create_post(self, db, sample_user):
        post = db.create_post("Test Post", "Content", sample_user.id)
        assert isinstance(post, Post)
        assert post.id == 1
        assert post.title == "Test Post"
        assert post.content == "Content"
        assert post.author_id == sample_user.id
        assert post.is_published is False
        assert isinstance(post.created_at, datetime)

    def test_create_post_invalid_author(self, db):
        post = db.create_post("Test Post", "Content", 999)
        assert post is None

    def test_get_post(self, db, sample_post):
        retrieved_post = db.get_post(sample_post.id)
        assert retrieved_post == sample_post

    def test_get_nonexistent_post(self, db):
        post = db.get_post(999)
        assert post is None

    def test_get_posts_by_author(self, db, sample_user):
        post1 = db.create_post("Post 1", "Content 1", sample_user.id)
        post2 = db.create_post("Post 2", "Content 2", sample_user.id)
        posts = db.get_posts_by_author(sample_user.id)
        assert len(posts) == 2
        assert post1 in posts
        assert post2 in posts

    def test_get_all_posts(self, db, sample_user):
        post1 = db.create_post("Post 1", "Content 1", sample_user.id)
        post2 = db.create_post("Post 2", "Content 2", sample_user.id)
        posts = db.get_all_posts()
        assert len(posts) == 2
        assert post1 in posts
        assert post2 in posts

    def test_update_post(self, db, sample_post):
        original_updated_at = sample_post.updated_at
        success = db.update_post(sample_post.id, title="Updated Title")
        assert success is True
        assert sample_post.title == "Updated Title"
        assert sample_post.updated_at != original_updated_at

    def test_update_nonexistent_post(self, db):
        success = db.update_post(999, title="Updated Title")
        assert success is False

    def test_delete_post(self, db, sample_post):
        success = db.delete_post(sample_post.id)
        assert success is True
        assert db.get_post(sample_post.id) is None

    def test_delete_nonexistent_post(self, db):
        success = db.delete_post(999)
        assert success is False


class TestCommentOperations:
    def test_create_comment(self, db, sample_user, sample_post):
        comment = db.create_comment("Test comment", sample_post.id, sample_user.id)
        assert isinstance(comment, Comment)
        assert comment.id == 1
        assert comment.content == "Test comment"
        assert comment.post_id == sample_post.id
        assert comment.author_id == sample_user.id
        assert comment.parent_id is None
        assert isinstance(comment.created_at, datetime)

    def test_create_comment_invalid_post(self, db, sample_user):
        comment = db.create_comment("Test comment", 999, sample_user.id)
        assert comment is None

    def test_create_comment_invalid_author(self, db, sample_post):
        comment = db.create_comment("Test comment", sample_post.id, 999)
        assert comment is None

    def test_create_reply_comment(self, db, sample_user, sample_post):
        parent_comment = db.create_comment("Parent comment", sample_post.id, sample_user.id)
        reply = db.create_comment("Reply comment", sample_post.id, sample_user.id, parent_comment.id)
        assert reply.parent_id == parent_comment.id

    def test_create_reply_invalid_parent(self, db, sample_user, sample_post):
        reply = db.create_comment("Reply comment", sample_post.id, sample_user.id, 999)
        assert reply is None

    def test_get_comment(self, db, sample_user, sample_post):
        comment = db.create_comment("Test comment", sample_post.id, sample_user.id)
        retrieved_comment = db.get_comment(comment.id)
        assert retrieved_comment == comment

    def test_get_nonexistent_comment(self, db):
        comment = db.get_comment(999)
        assert comment is None

    def test_get_comments_by_post(self, db, sample_user, sample_post):
        comment1 = db.create_comment("Comment 1", sample_post.id, sample_user.id)
        comment2 = db.create_comment("Comment 2", sample_post.id, sample_user.id)
        comments = db.get_comments_by_post(sample_post.id)
        assert len(comments) == 2
        assert comment1 in comments
        assert comment2 in comments

    def test_delete_comment(self, db, sample_user, sample_post):
        comment = db.create_comment("Test comment", sample_post.id, sample_user.id)
        success = db.delete_comment(comment.id)
        assert success is True
        assert db.get_comment(comment.id) is None

    def test_delete_nonexistent_comment(self, db):
        success = db.delete_comment(999)
        assert success is False

    def test_delete_post_cascades_comments(self, db, sample_user, sample_post):
        comment = db.create_comment("Test comment", sample_post.id, sample_user.id)
        db.delete_post(sample_post.id)
        assert db.get_comment(comment.id) is None
