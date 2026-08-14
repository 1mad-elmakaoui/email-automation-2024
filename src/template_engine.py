from jinja2 import Environment
from jinja2 import FileSystemLoader
from jinja2 import StrictUndefined


class TemplateEngine:

    def __init__(self, template_directory: str):

        self.environment = Environment(
            loader=FileSystemLoader(
                template_directory
            ),
            undefined=StrictUndefined,
            autoescape=False,
        )

    def render(
        self,
        template_name: str,
        context: dict
    ) -> str:

        filename = f"{template_name}.txt"

        template = self.environment.get_template(
            filename
        )

        return template.render(**context)