"""
core/routers.py

AppRouter: Routes database read/write/migrate/relation operations.

Routing rules:
  - products_app  →  'products_db'
  - users_app + all Django internals (auth, admin, contenttypes, sessions)  →  'default'

Cross-database foreign key (Post.user):
  allow_relation returns True explicitly to permit ORM traversal across DB boundary.
  db_constraint=False on the ForeignKey prevents the RDBMS from enforcing it.
"""

class AppRouter:
    """
    A database router to control all database operations on models in the
    users_app, products_app, and core applications.
    """

    def db_for_read(self, model, **hints):
        """
        Point all read operations on products_app models to 'products_db'.
        """
        if model._meta.app_label == 'products_app':
            return 'products_db'
        return 'default'

    def db_for_write(self, model, **hints):
        """
        Point all write operations on products_app models to 'products_db'.
        """
        if model._meta.app_label == 'products_app':
            return 'products_db'
        return 'default'

    def allow_relation(self, obj1, obj2, **hints):
        """
        Allow any relation between models. Returning True is required to support
        cross-database relationships (like Post -> User) when the objects
        reside on different physical database connections (default and products_db).
        """
        return True

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        """
        Ensure that the products_app models only migrate on 'products_db',
        and users_app / standard django apps migrate only on 'default'.
        """
        if app_label == 'products_app':
            return db == 'products_db'
        
        # Django's system apps (admin, auth, contenttypes, sessions) and users_app go to default DB
        if app_label in ['users_app', 'auth', 'admin', 'contenttypes', 'sessions']:
            return db == 'default'

        # Default fallback for other apps (if any) is the default database
        return db == 'default'
