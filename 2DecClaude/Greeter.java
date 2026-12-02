public class Greeter {
    private final String name;

    public Greeter(String name) {
        this.name = name;
    }

    public static void main(String[] args) {
        Greeter greeter = new Greeter("World");
        System.out.println("Hello, " + greeter.name + "!");
    }
}
