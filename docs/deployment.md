# Deployment Documentation for Django MobileNet Project

This document outlines the steps required to deploy the Django MobileNet project on Render.

## Prerequisites

1. **Render Account**: Ensure you have a Render account. Sign up at [Render](https://render.com).
2. **Git**: Make sure you have Git installed on your machine to push your code to Render.

## Project Structure

The project is structured as follows:

```
django-mobilenet-render
├── manage.py
├── requirements.txt
├── runtime.txt
├── Procfile
├── render.yaml
├── Dockerfile
├── README.md
├── mobilenet_project
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── api
│   ├── migrations
│   │   └── __init__.py
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── serializers.py
│   ├── tests.py
│   ├── templates
│   │   └── api
│   │       ├── base.html
│   │       └── upload.html
│   └── static
│       └── api
│           ├── css
│           │   └── styles.css
│           └── js
│               └── app.js
├── ml
│   ├── __init__.py
│   ├── mobilenet.py
│   ├── trainer.py
│   └── utils.py
├── media
│   └── uploads
├── scripts
│   └── preprocess.py
└── docs
    └── deployment.md
```

## Steps to Deploy

1. **Clone the Repository**: Clone your project repository to your local machine.

   ```bash
   git clone <your-repo-url>
   cd django-mobilenet-render
   ```

2. **Create a New Web Service on Render**:
   - Go to your Render dashboard.
   - Click on "New" and select "Web Service".
   - Connect your GitHub or GitLab account and select the repository you just cloned.

3. **Configure the Service**:
   - **Environment**: Choose `Docker`.
   - **Dockerfile**: Ensure that the path to your `Dockerfile` is correct.
   - **Build Command**: Leave it as default unless you have specific build commands.
   - **Start Command**: Set it to `gunicorn mobilenet_project.wsgi`.

4. **Set Environment Variables**:
   - In the Render dashboard, navigate to the "Environment" section of your service.
   - Add any necessary environment variables, such as `DEBUG`, `SECRET_KEY`, and database configurations.

5. **Deploy**:
   - Click on "Create Web Service" to start the deployment process.
   - Render will build your Docker image and deploy your application.

6. **Access Your Application**:
   - Once the deployment is complete, Render will provide a URL to access your application.

## Post-Deployment

- Ensure that your media files are correctly configured to be served.
- Test the image upload functionality to verify that the MobileNet model is working as expected.
- Monitor the logs in the Render dashboard for any errors or issues.

## Conclusion

You have successfully deployed the Django MobileNet project on Render. For further customization and scaling, refer to the Render documentation.